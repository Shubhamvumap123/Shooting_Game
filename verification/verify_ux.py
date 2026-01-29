from playwright.sync_api import sync_playwright

def run(playwright):
    browser = playwright.chromium.launch()
    page = browser.new_page()
    try:
        page.goto("http://localhost:3001")

        # Wait for the modal to be visible
        page.wait_for_selector("text=Mission Brief")

        # Take screenshot of the page with the modal
        page.screenshot(path="verification/1_guide_modal.png")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        browser.close()

with sync_playwright() as playwright:
    run(playwright)
