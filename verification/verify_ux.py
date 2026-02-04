from playwright.sync_api import sync_playwright, expect
import time

def verify_ux():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()

        # Navigate to the app
        print("Navigating to app...")
        try:
            page.goto("http://localhost:3001", timeout=60000)
        except Exception as e:
            print(f"Error navigating: {e}")
            return

        # Wait for the Mission Brief to appear
        print("Waiting for Mission Brief...")
        try:
            page.wait_for_selector("text=Mission Brief", timeout=10000)
        except Exception as e:
            print(f"Timeout waiting for Mission Brief: {e}")
            page.screenshot(path="verification/error_screenshot.png")
            return

        # Take a screenshot of the Mission Brief
        print("Taking screenshot of Mission Brief...")
        modal = page.get_by_role("dialog")
        modal.screenshot(path="verification/1_guide_modal.png")

        # Close the modal
        print("Clicking ENGAGE...")
        page.get_by_role("button", name="ENGAGE").click()

        # Wait for game to be active
        time.sleep(1)
        page.screenshot(path="verification/2_game_active.png")

        browser.close()
        print("Done.")

if __name__ == "__main__":
    verify_ux()

