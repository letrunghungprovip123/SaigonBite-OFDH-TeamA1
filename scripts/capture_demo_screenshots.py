"""
Capture clean, unclipped live application screenshots (1440x900 @2x) for Part 3 Report & Slides.
Author: Le Trung Hung (522H0032) — Team A1
"""

from __future__ import annotations

import urllib.request
from pathlib import Path
from playwright.sync_api import Page, sync_playwright

CHROME_PATH = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
BASE_URL = "http://127.0.0.1:8000"
OUT_DIR = Path(__file__).resolve().parents[1] / "docs" / "demo_screenshots"


def reset_demo_db() -> None:
    req = urllib.request.Request(f"{BASE_URL}/api/demo/reset", method="POST")
    with urllib.request.urlopen(req, timeout=10) as resp:
        assert resp.status == 200


def prepare_clean_viewport(page: Page) -> None:
    """Clear lingering toast overlays and scroll to top of page before capture."""
    page.evaluate(
        """() => {
            window.scrollTo({ top: 0, behavior: 'instant' });
            const tc = document.getElementById('toast-container');
            if (tc) tc.innerHTML = '';
        }"""
    )
    page.wait_for_timeout(150)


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

        # 1. Storefront v3.1 Fresh Emerald (Hero + Food Photos + Multi-Brand Bag + Tourist Quote & SAIGON10)
        page.goto(BASE_URL, wait_until="networkidle")
        page.wait_for_selector("#uc1-menu-grid button:not([disabled])", timeout=10000)
        page.click("#btn-cust-tourist")
        first_add = page.locator("#uc1-menu-grid button:not([disabled])").first
        if first_add.count() > 0:
            first_add.click()
            page.wait_for_timeout(150)
        page.click("#btn-request-quote")
        page.wait_for_selector("#uc1-quote-result:not(.hidden)", timeout=10000)
        page.fill("#uc1-voucher-input", "SAIGON10")
        page.click("#btn-apply-voucher")
        page.wait_for_selector("#uc1-q-voucher-row:not(.hidden)", timeout=10000)
        page.wait_for_timeout(600)
        prepare_clean_viewport(page)
        page.screenshot(path=str(OUT_DIR / "01_live_uc1_consumer_order.png"), full_page=False)

        # 2. Staff Portal -> 1-Click Sign-In (Administrator) -> Hub Operations (UC2)
        page.click("#btn-open-portal")
        page.wait_for_selector("#staff-signin-view:not(.hidden)", timeout=10000)
        page.wait_for_timeout(300)
        page.click("#btn-signin-admin")
        page.wait_for_selector("#uc2-hubs-grid > *", timeout=10000)
        page.wait_for_timeout(500)
        prepare_clean_viewport(page)
        page.screenshot(path=str(OUT_DIR / "02_live_uc2_admin_hubs.png"), full_page=False)

        # 3. Switch Role -> Kitchen Staff -> Kitchen Display Dark KDS (UC3)
        page.click("#btn-switch-role")
        page.wait_for_selector("#staff-signin-view:not(.hidden)", timeout=10000)
        page.click("#btn-signin-kitchen")
        page.wait_for_selector("#uc3-queue-list > *", timeout=10000)
        page.locator("#uc3-queue-list > *").first.click()
        page.wait_for_selector("#uc3-inspector-body:not(.hidden)", timeout=10000)
        page.wait_for_timeout(500)
        prepare_clean_viewport(page)
        page.screenshot(path=str(OUT_DIR / "03_live_uc3_dark_kds.png"), full_page=False)

        # 4. Switch Role -> Operations Manager -> Analytics BI Reports (UC4)
        page.click("#btn-switch-role")
        page.wait_for_selector("#staff-signin-view:not(.hidden)", timeout=10000)
        page.click("#btn-signin-manager")
        page.wait_for_selector("#uc4-nfr-strip:not(.hidden)", timeout=10000)
        page.wait_for_timeout(1200)  # Let Chart.js animations finish cleanly
        prepare_clean_viewport(page)
        page.screenshot(path=str(OUT_DIR / "04_live_uc4_executive_bi.png"), full_page=False)

        # 5. Swagger UI API Docs (/docs) — collapse tags to showcase all 6 route groups in one clean frame
        page.goto(f"{BASE_URL}/docs", wait_until="networkidle")
        page.wait_for_selector(".opblock-tag", timeout=10000)
        page.wait_for_timeout(500)
        page.evaluate(
            """() => {
                // Keep UC3 expanded and compact margins so Reference, UC1-UC4, and System all fit cleanly
                const info = document.querySelector('.swagger-ui .info');
                if (info) info.style.margin = '10px 0';
                const scheme = document.querySelector('.swagger-ui .scheme-container');
                if (scheme) scheme.style.padding = '8px 0';
                document.querySelectorAll('.swagger-ui .opblock').forEach((el) => {
                    el.style.marginBottom = '4px';
                });
                const tags = Array.from(document.querySelectorAll('.opblock-tag-section'));
                tags.forEach((sec) => {
                    const isOpen = sec.classList.contains('is-open');
                    const hdr = sec.querySelector('.opblock-tag');
                    const text = hdr ? hdr.textContent : '';
                    if (isOpen && !text.includes('UC3')) {
                        hdr.click();
                    }
                    if (hdr) {
                        hdr.style.padding = '6px 12px 6px 8px';
                        hdr.style.marginBottom = '3px';
                    }
                });
                window.scrollTo({ top: 0, behavior: 'instant' });
            }"""
        )
        page.wait_for_timeout(400)
        page.screenshot(path=str(OUT_DIR / "05_live_swagger_api_docs.png"), full_page=False)

        browser.close()

    reset_demo_db()
    for fname in sorted(OUT_DIR.glob("*.png")):
        size_kb = fname.stat().st_size / 1024.0
        print(f"CAPTURED {fname.name}: {size_kb:.1f} KB")
        assert size_kb > 30.0, f"Screenshot {fname} unexpectedly small!"


if __name__ == "__main__":
    main()
