from playwright.sync_api import sync_playwright

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)

    context = browser.new_context()

    page = context.new_page()

    page.goto("https://www.linkedin.com/login")

    print("Login manually in LinkedIn")
    input("Press Enter after login is completed...")

    context.storage_state(path="data/linkedin_state.json")

    print("Login session saved successfully!")

    browser.close()