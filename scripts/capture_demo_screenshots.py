"""
Capture high-resolution live application screenshots (1440x900) for Part 3 Report & Slides.
Author: Le Trung Hung (522H0032) — Team A1
"""

from __future__ import annotations

import urllib.request
from pathlib import Path
from playwright.sync_api import sync_playwright

CHROME_PATH = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
BASE_URL = "http://127.0.0.1:8000"
OUT_DIR = Path(__file__).resolve().parents[1] / "docs" / "demo_screenshots"


def reset_demo_db() -> None:
    req = urllib.request.Request(f"{BASE_URL}/api/demo/reset", method="POST")
    with urllib.request.urlopen(req, timeout=10) as resp:
        assert resp.status == 200


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    reset_demo_db()

    with sync_playwright() as p:
        browser = p.chromium.launch(
            executable_path=CHROME_PATH,
            headless=True,
            args=["--no-sandbox", "--disable-gpu"],
        )
        page = browser.new_page(viewport={"width": 1440, "height": 900}, device_scale_factor=2)

        # 1. UC1 Consumer Culinary (Foreign Tourist + Quotation + CartoDB Map)
        page.goto(BASE_URL, wait_until="networkidle")
        page.wait_for_selector("#uc1-menu-grid > *", timeout=10000)
        page.click("#btn-cust-tourist")
        # Ensure at least 1 item in cart (click first Add button if cart empty)
        if page.locator("#uc1-cart-items button").count() == 0:
            first_add = page.locator("#uc1-menu-grid button:not([disabled])").first
            if first_add.count() > 0:
                first_add.click()
        page.click("#btn-request-quote")
        page.wait_for_selector("#uc1-quote-result:not(.hidden)", timeout=10000)
        page.fill("#uc1-voucher-input", "SAIGON10")
        page.click("#btn-apply-voucher")
        page.wait_for_selector("#uc1-q-voucher-row:not(.hidden)", timeout=10000)
        page.wait_for_timeout(1200)  # Let Leaflet tiles settle
        page.screenshot(path=str(OUT_DIR / "01_live_uc1_consumer_order.png"), full_page=False)

        # 2. UC2 Admin Hubs & Segmented Load Meter
        page.click('button[data-tab="uc2"]')
        page.wait_for_selector("#uc2-hubs-grid > *", timeout=10000)
        page.wait_for_timeout(500)
        page.screenshot(path=str(OUT_DIR / "02_live_uc2_admin_hubs.png"), full_page=False)

        # 3. UC3 Obsidian Dark KDS + Order #1006 (SLA Alert + Masked PII)
        page.click('button[data-tab="uc3"]')
        page.wait_for_selector("#uc3-queue-list > *", timeout=10000)
        page.locator("#uc3-queue-list > *").first.click()
        page.wait_for_selector("#uc3-inspector-body:not(.hidden)", timeout=10000)
        page.wait_for_timeout(600)
        page.screenshot(path=str(OUT_DIR / "03_live_uc3_dark_kds.png"), full_page=False)

        # 4. UC4 Executive BI Reports + Chart.js + NFR Proof Strip
        page.click('button[data-tab="uc4"]')
        page.click("#btn-uc4-generate")
        page.wait_for_selector("#uc4-nfr-strip:not(.hidden)", timeout=10000)
        page.wait_for_timeout(1200)  # Let Chart.js animations finish
        page.screenshot(path=str(OUT_DIR / "04_live_uc4_executive_bi.png"), full_page=False)

        # 5. Swagger UI API Docs (/docs)
        page.goto(f"{BASE_URL}/docs", wait_until="networkidle")
        page.wait_for_selector(".opblock-tag", timeout=10000)
        page.wait_for_timeout(600)
        page.screenshot(path=str(OUT_DIR / "05_live_swagger_api_docs.png"), full_page=False)

        browser.close()

    reset_demo_db()
    for fname in sorted(OUT_DIR.glob("*.png")):
        size_kb = fname.stat().st_size / 1024.0
        print(f"CAPTURED {fname.name}: {size_kb:.1f} KB")
        assert size_kb > 30.0, f"Screenshot {fname} unexpectedly small!"


if __name__ == "__main__":
    main()
