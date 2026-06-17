"""Header navigation across main catalog pages."""

import pytest
from selenium.webdriver.common.by import By

from tests.pages.base_page import BasePage
from tests.pages.home_page import HomePage


NAV_PAGES = [
    ("Home", "index.html", "Khaadi"),
    ("Fabric", "fabric.html", "Fabric"),
    ("Pret", "ready-to-wear.html", "Pret"),
    ("New In", "new-in.html", "New In"),
    ("Sale", "sale.html", "Sale"),
    ("InstKhaadi", "instakhaadi.html", "InstKhaadi"),
    ("Now Happening", "now-happening.html", "Now Happening"),
]


@pytest.mark.smoke
@pytest.mark.parametrize("link_text,url_part,title_part", NAV_PAGES)
def test_header_nav_links(driver, base_url, link_text, url_part, title_part):
    page = HomePage(driver, base_url)
    page.open("/index.html")
    page.wait_for_home_loaded()
    page.click_nav(link_text)

    assert url_part in driver.current_url
    assert title_part in driver.title


@pytest.mark.smoke
def test_logo_returns_to_home(driver, base_url):
    page = BasePage(driver, base_url)
    page.open("/fabric.html")
    page.wait_for_products()

    logo = driver.find_element(*BasePage.LOGO)
    page.safe_click(logo)

    assert driver.current_url.rstrip("/").endswith("index.html") or "index.html" in driver.current_url


@pytest.mark.smoke
def test_footer_links_about_and_policies(driver, base_url):
    page = HomePage(driver, base_url)
    page.open("/index.html")

    about_link = driver.find_element(
        By.CSS_SELECTOR, 'footer a.footer__link[href="about.html"]'
    )
    page.safe_click(about_link)
    assert "about.html" in driver.current_url
    assert "Our Story" in driver.title or "Story" in driver.title
