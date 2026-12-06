"""Exercise the offline demo using only fixture installations."""
import os
from pathlib import Path

from playwright.sync_api import sync_playwright


def run():
    demo = Path(__file__).resolve().parents[1] / "docs" / "skill-advisor-demo.html"
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"))
        for width in (360, 1280):
            page = browser.new_page(viewport={"width": width, "height": 800})
            page.goto(demo.as_uri())
            for index, choice, version, outcome in (
                (0, "Decline", "1.2.0", "Declined"),
                (0, "Simulate approval", "1.3.0", "Approved in demo"),
                (4, "Simulate approval", "0.8.0", "Verification failed · restored"),
            ):
                page.locator("#check").click()
                cards = page.locator("article")
                assert cards.count() == 5
                for fixed in (1, 2, 3):
                    assert cards.nth(fixed).locator("button").count() == 0
                card = cards.nth(index)
                card.locator("summary").click()
                assert card.locator(".note").is_visible()
                card.get_by_role("button", name=choice).click()
                assert card.locator("dd").nth(1).inner_text() == version
                assert card.locator(".state").inner_text() == outcome
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
            page.close()
        browser.close()


if __name__ == "__main__":
    run()
