"""Write Selenium test results for the dashboard frontend."""

import json
from datetime import datetime, timezone
from pathlib import Path

SITE_ROOT = Path(__file__).resolve().parent.parent
RESULTS_DIR = SITE_ROOT / "test-results"
RESULTS_JSON = RESULTS_DIR / "results.json"
DASHBOARD_HTML = SITE_ROOT / "test-dashboard.html"


def _friendly_name(nodeid: str) -> str:
    if "::" not in nodeid:
        return nodeid
    test_part = nodeid.split("::", 1)[1]
    if "[" in test_part:
        base, params = test_part.split("[", 1)
        params = params.rstrip("]")
        return f"{base.replace('_', ' ')} ({params})"
    return test_part.replace("_", " ")


def _module_label(filepath: str) -> str:
    name = Path(filepath).stem.replace("test_", "").replace("_", " ")
    return name.title()


def build_report(test_results: list[dict], exit_status: int) -> dict:
    passed = sum(1 for t in test_results if t["status"] == "passed")
    failed = sum(1 for t in test_results if t["status"] == "failed")
    skipped = sum(1 for t in test_results if t["status"] == "skipped")
    total_duration = round(sum(t.get("duration", 0) for t in test_results), 2)

    by_file: dict[str, list] = {}
    for item in test_results:
        key = item["file"]
        by_file.setdefault(key, []).append(item)

    suites = []
    for filepath in sorted(by_file.keys()):
        tests = by_file[filepath]
        suites.append(
            {
                "file": filepath,
                "label": _module_label(filepath),
                "passed": sum(1 for t in tests if t["status"] == "passed"),
                "failed": sum(1 for t in tests if t["status"] == "failed"),
                "skipped": sum(1 for t in tests if t["status"] == "skipped"),
                "tests": [
                    {
                        "id": t["nodeid"],
                        "name": _friendly_name(t["nodeid"]),
                        "status": t["status"],
                        "duration": round(t.get("duration", 0), 2),
                        "message": t.get("message", ""),
                        "markers": t.get("markers", []),
                    }
                    for t in tests
                ],
            }
        )

    return {
        "project": "Khaadi Website",
        "framework": "Selenium + pytest",
        "generatedAt": datetime.now(timezone.utc).isoformat(),
        "exitStatus": exit_status,
        "summary": {
            "total": len(test_results),
            "passed": passed,
            "failed": failed,
            "skipped": skipped,
            "duration": total_duration,
        },
        "suites": suites,
        "tests": [
            {
                "id": t["nodeid"],
                "name": _friendly_name(t["nodeid"]),
                "file": t["file"],
                "module": _module_label(t["file"]),
                "status": t["status"],
                "duration": round(t.get("duration", 0), 2),
                "message": t.get("message", ""),
                "markers": t.get("markers", []),
            }
            for t in test_results
        ],
    }


def write_report(test_results: list[dict], exit_status: int) -> None:
    report = build_report(test_results, exit_status)
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    RESULTS_JSON.write_text(json.dumps(report, indent=2), encoding="utf-8")

    template = (Path(__file__).parent / "dashboard_template.html").read_text(encoding="utf-8")
    html = template.replace("/*__TEST_RESULTS__*/", json.dumps(report))
    DASHBOARD_HTML.write_text(html, encoding="utf-8")
