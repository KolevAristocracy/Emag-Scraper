import time

from playwright.sync_api import sync_playwright
from database import DatabaseManager


class EmagScraper:
    def __init__(self, headless=True, db_manager=None, notifier=None):
        self.headless = headless
        self.db = db_manager or DatabaseManager(notifier=notifier)
        self.notifier = notifier # Accept TelegramNotifier instance
        self.browser = None
        self.context = None # remove later if not used
        self.page = None

    def __enter__(self):
        self.pw = sync_playwright().start()
        self.browser = self.pw.chromium.launch(headless=self.headless)
        self.context = self.browser.new_context()
        self.page = self.context.new_page()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.browser.close()
        self.pw.stop()

    def open_homepage(self, url='https://www.emag.bg/'):
        self.page.goto(url, wait_until='networkidle')

    def hover_health_category(self):
        selector = 'li.megamenu-list-department:has-text("Здраве и красота")'

        # hover the health category
        self.page.hover(selector)
        self.page.wait_for_timeout(2000) # wait 2 seconds

    def click_category(self):
        # click the category
        selector = 'li.megamenu-column div.megamenu-group a:has-text("Машинки за подстригване и тримери")'
        self.page.click(selector)
        self.page.wait_for_timeout(2000) # wait 2 seconds

    def get_offers(self, limit: int = 5):
        selector = '.card-v2'
        return self.scrape_list(selector, limit)

    def scrape_list(self, selector: str, limit: int = 5):
        query = self.page.query_selector_all(selector)

        results = []

        for card in query[:limit]:
            name_el = card.query_selector('a.card-v2-title')
            price_el = card.query_selector('.product-new-price')
            url_el = card.query_selector('a.card-v2-title')

            if not (name_el and price_el and url_el):
                continue

            name = name_el.inner_text().strip()
            url = url_el.get_attribute('href')
            price_text = (
                price_el.inner_text()
                .replace("\xa0", "")
                .replace("лв.", "")
                .replace(",", ".")
                .strip()
            )

            try:
                price = float(price_text)
            except ValueError:
                continue

            results.append({"Name": str(name), "Price": price, "URL": url})

            # print(type(name), repr(name)) # used for debugging what type is the variables
            # Save to database

            self.db.save_product(name, url, price)

        return results

