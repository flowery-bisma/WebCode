#!/usr/bin/env python3
"""Run Selenium tests and open the results dashboard."""

import subprocess
import sys
import webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DASHBOARD = ROOT / "test-dashboard.html"


def main() -> int:
    print("Running Khaadi Selenium tests…")
    result = subprocess.run([sys.executable, "-m", "pytest"], cwd=ROOT)

    if DASHBOARD.exists():
        print(f"\nDashboard updated: {DASHBOARD}")
        webbrowser.open(DASHBOARD.as_uri())
    else:
        print("Dashboard was not generated. Check pytest output.")

    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
