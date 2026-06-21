from bots.linkedin import start_linkedin

p, browser, context, page = start_linkedin()

page.goto(
    "https://www.linkedin.com/jobs/search/?keywords=AWS%20DevOps%20Engineer"
)

page.wait_for_timeout(5000)

jobs = page.locator("a[href*='/jobs/view/']")

print("Jobs found:", jobs.count())

if jobs.count() > 0:

    jobs.first.click()

    page.wait_for_timeout(3000)

    easy_apply = page.locator("text=Easy Apply")

    if easy_apply.count() > 0:
        print("Easy Apply Found")
    else:
        print("No Easy Apply")

input("Press Enter...")

browser.close()
p.stop()