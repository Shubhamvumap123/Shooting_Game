from playwright.sync_api import sync_playwright
import time

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        try:
            print("Navigating to game...")
            page.goto("http://localhost:3001")

            # Wait for Mission Brief
            print("Waiting for Mission Brief...")
            page.wait_for_selector("text=Mission Brief")

            # Click ENGAGE
            print("Clicking ENGAGE...")
            page.click("text=ENGAGE")

            # Wait for game to be active (canvas visible)
            print("Waiting for canvas...")
            page.wait_for_selector("canvas")

            # Wait a bit for stars to animate
            time.sleep(2)

            # Take screenshot
            print("Taking screenshot...")
            page.screenshot(path="verification/stars_optimized.png")
            print("Screenshot saved to verification/stars_optimized.png")

        except Exception as e:
            print(f"Error: {e}")
        finally:
            browser.close()

if __name__ == "__main__":
    run()
