"""Pytest fixtures: local HTTP server and Selenium WebDriver."""

import os
import socket
import subprocess
import sys
import time
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

SITE_ROOT = Path(__file__).resolve().parent.parent

_test_results: list[dict] = []


def _find_free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


@pytest.fixture(scope="session")
def base_url():
    """Serve the static Khaadi site over HTTP (required for localStorage and routing)."""
    port = _find_free_port()
    process = subprocess.Popen(
        [sys.executable, "-m", "http.server", str(port), "--bind", "127.0.0.1"],
        cwd=str(SITE_ROOT),
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    url = f"http://127.0.0.1:{port}"
    deadline = time.time() + 10
    while time.time() < deadline:
        try:
            with socket.create_connection(("127.0.0.1", port), timeout=0.5):
                break
        except OSError:
            time.sleep(0.1)
    else:
        process.kill()
        raise RuntimeError(f"Local server failed to start on port {port}")

    yield url

    process.terminate()
    try:
        process.wait(timeout=5)
    except subprocess.TimeoutExpired:
        process.kill()


@pytest.fixture
def driver(base_url):
    """Chrome WebDriver with headless mode (set HEADLESS=0 to see the browser)."""
    options = Options()
    if os.environ.get("HEADLESS", "1") != "0":
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    service = Service(ChromeDriverManager().install())
    browser = webdriver.Chrome(service=service, options=options)
    browser.implicitly_wait(5)
    browser.set_page_load_timeout(30)

    yield browser

    browser.quit()


@pytest.fixture
def empty_cart(driver, base_url):
    """Clear cart localStorage before and after a test (requires a real origin)."""
    driver.get(f"{base_url}/index.html")
    driver.execute_script("window.localStorage.removeItem('cart');")
    yield
    driver.execute_script("window.localStorage.removeItem('cart');")


def _short_error(report) -> str:
    if not report.failed:
        return ""
    text = str(report.longrepr) if report.longrepr else ""
    return text[:2000] + ("…" if len(text) > 2000 else "")


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when != "call":
        return

    markers = [m.name for m in item.iter_markers() if m.name not in ("parametrize",)]
    _test_results.append(
        {
            "nodeid": item.nodeid,
            "file": item.location[0],
            "status": report.outcome,
            "duration": getattr(report, "duration", 0) or 0,
            "message": _short_error(report),
            "markers": markers,
        }
    )


@pytest.hookimpl(trylast=True)
def pytest_sessionfinish(session, exitstatus):
    from tests.report_generator import write_report

    write_report(_test_results, exitstatus)
