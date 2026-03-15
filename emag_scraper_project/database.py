import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, Product
from datetime import datetime

load_dotenv()

class DatabaseManager:
    def __init__(
            self,
            db_path=f"postgresql+psycopg2://{os.getenv('DB_USER')}:{os.getenv('DB_PASS')}"
                    f"@{os.getenv('POSTGRES_HOST')}:5432/{os.getenv('DB_NAME')}",
            notifier=None
    ):

        self.engine = create_engine(db_path)
        Base.metadata.create_all(self.engine)
        self.Session = sessionmaker(bind=self.engine)
        self.notifier = notifier # optional TelegramNotifier

    def save_product(self, name, url, price):
        """Insert or update a product and detect price drops"""
        session = self.Session()
        product = session.query(Product).filter_by(url=url).first()

        if product:
            if product.price != price:

                if price > product.highest_price:
                    product.highest_price = price
                elif price < product.lowest_price:
                    product.lowest_price = price

                old_price = product.price
                product.old_price = old_price
                product.price = price
                product.last_checked = datetime.now()

                # saving changes to db
                self.commit_to_db(session)

                # Check if there is a discount or increased price
                if price < old_price:
                    msg = f"⬇️ <b>Discount Alert!</b>\n{name}\n💰 {old_price:.2f} → <b>{price:.2f} лв.</b>\n🔗 {url}"
                    print(msg)
                    if self.notifier:
                        self.notifier.send_message(msg)

                elif price > old_price:
                    msg = (f"‼️<b>Price Increase Alert!</b> ‼️\n{name}\n💰 {old_price:.2f} → <b>{price:.2f} лв.</b>\n"
                           f"🔗 {url}")
                    print(msg)
                    if self.notifier:
                        self.notifier.send_message(msg)


        else:
            product = Product(name=name, url=url, price=price, old_price=price, highest_price=price, lowest_price=price)
            session.add(product)

            # saving changes to db
            self.commit_to_db(session)

    def commit_to_db(self, session):
        session.commit()
        session.close()
