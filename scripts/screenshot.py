"""Capture high-DPI Editorial Studio screenshots from a running Moirai demo server.

Usage:
    moirai serve --demo --port 8011
    python scripts/screenshot.py http://127.0.0.1:8011
"""

from __future__ import annotations

from pathlib import Path
import sys

from playwright.sync_api import sync_playwright

URL = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8000"
DOCS = Path(__file__).resolve().parent.parent / "docs"


def capture_all() -> None:
    DOCS.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome", headless=True)
        context = browser.new_context(
            viewport={"width": 1480, "height": 960},
            device_scale_factor=2,
        )
        page = context.new_page()
        page.goto(URL, wait_until="networkidle")
        page.wait_for_selector(".manuscript-folio", timeout=30_000)

        # 1. Select Chapter 3 on English showcase to show Atropos Surgical Diff
        ch3_btn = page.locator("#chapter-select-3")
        if ch3_btn.count() > 0:
            ch3_btn.click()
            page.wait_for_timeout(350)
        diff_btn = page.locator("#prose-view-diff")
        if diff_btn.count() > 0:
            diff_btn.click()
            page.wait_for_timeout(350)
        page.screenshot(path=str(DOCS / "studio-surgical-diff.png"))

        # 2. Switch to Tab 02: Epistemic Matrix & Dramatic Irony Ledger
        page.click("#tab-btn-epistemic")
        page.wait_for_selector(".ledger-table", timeout=10_000)
        page.wait_for_timeout(350)
        page.screenshot(path=str(DOCS / "studio-epistemic-matrix.png"))

        # 3. Switch to Chinese showcase novel + Chinese UI + Tab 04 Lachesis Sandbox
        zh_folio = page.locator("#folio-select-tide-astrarium")
        if zh_folio.count() > 0:
            zh_folio.click()
            page.wait_for_timeout(450)
        page.click("#lang-switch-zh")
        page.click("#tab-btn-lachesis")
        page.wait_for_selector(".branch-grid", timeout=10_000)
        page.wait_for_timeout(350)
        page.screenshot(path=str(DOCS / "studio-lachesis-zh.png"))

        browser.close()

    print(
        "Saved screenshots:",
        DOCS / "studio-surgical-diff.png",
        DOCS / "studio-epistemic-matrix.png",
        DOCS / "studio-lachesis-zh.png",
    )


if __name__ == "__main__":
    capture_all()
