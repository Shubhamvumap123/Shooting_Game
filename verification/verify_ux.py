import os
from playwright.sync_api import sync_playwright, expect

def test_ux(page):
    print("Navigating to app...")
    try:
        page.goto("http://localhost:3000", timeout=60000)
    except Exception as e:
        print(f"Navigation failed: {e}")
        # Try to debug by checking if port is open?
        # Assuming it's running
        raise

    print("Checking Mission Brief...")
    # 2. Assert "Mission Brief" is visible
    brief = page.get_by_role("heading", name="Mission Brief")
    expect(brief).to_be_visible()

    # 3. Screenshot the modal to verify Key styling
    print("Taking screenshot 1...")
    page.screenshot(path="verification/1_guide_modal.png")

    # 4. Verify that "W" is inside a kbd element (conceptually)
    # We can check if there are kbd elements
    kbds = page.locator("kbd")
    count = kbds.count()
    print(f"Found {count} kbd elements")
    if count == 0:
        raise Exception("No kbd elements found! Styles might be missing.")

    # 5. Act: Start Game
    print("Starting game...")
    page.get_by_role("button", name="ENGAGE").click()

    # 6. Verify game started (canvas is there, modal gone)
    expect(brief).not_to_be_visible()
    print("Taking screenshot 2...")
    page.screenshot(path="verification/2_game_active.png")
    print("Test Complete.")

if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        try:
            test_ux(page)
        except Exception as e:
            print(f"Test failed: {e}")
            page.screenshot(path="verification/error.png")
            raise
        finally:
            browser.close()
