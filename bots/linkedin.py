from playwright.sync_api import sync_playwright


def start_linkedin():

    p = sync_playwright().start()

    browser = p.chromium.launch(
        headless=False
    )

    context = browser.new_context(
        storage_state="data/linkedin_state.json"
    )

    page = context.new_page()

    return p, browser, context, page