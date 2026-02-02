from playwright.sync_api import sync_playwright, expect
import time

def run(playwright):
    browser = playwright.chromium.launch(headless=True)
    context = browser.new_context()
    page = context.new_page()

    # Go to app
    print("Navigating to app...")
    try:
        page.goto("http://localhost:3000", timeout=60000)
    except Exception as e:
        print(f"Error navigating: {e}")
        browser.close()
        return

    # Wait for the modal to be visible
    print("Waiting for Mission Brief...")
    expect(page.get_by_text("Mission Brief")).to_be_visible()

    # Take screenshot of the modal to verify Key styling
    print("Taking screenshot of modal...")
    page.screenshot(path="verification/1_guide_modal.png")

    # Click start to dismiss modal and verify game active
    print("Clicking ENGAGE...")
    page.get_by_role("button", name="ENGAGE").click()

    # Wait for canvas (game started) - though it's always there, maybe check modal gone
    expect(page.get_by_text("Mission Brief")).not_to_be_visible()

    # Take screenshot of game
    print("Taking screenshot of game...")
    page.screenshot(path="verification/2_game_active.png")

    browser.close()
    print("Done.")

with sync_playwright() as playwright:
    run(playwright)
