from dotenv import load_dotenv
import os
import time

# from database import DatabaseManager
from emag_scraper import EmagScraper
from notifier import TelegramNotifier

if __name__ == '__main__':
    # Configure Telegram bot
    load_dotenv()

    BOT_TOKEN = os.getenv("BOT_TOKEN")
    CHAT_ID = os.getenv("CHAT_ID")

    # db = DatabaseManager()
    notifier = TelegramNotifier(BOT_TOKEN, CHAT_ID)


    with EmagScraper(headless=True, notifier=notifier) as scraper:
        scraper.open_homepage()
        scraper.hover_health_category()
        scraper.click_category()

        offers = scraper.get_offers(limit=100)

        print(f"\nPrice check completed: {time.asctime()}\n")
        # for offer in offers:
        #     print(offer)
