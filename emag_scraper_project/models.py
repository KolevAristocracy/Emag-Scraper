from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.orm import declarative_base
from datetime import datetime

Base = declarative_base()



class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False, unique=True)
    url = Column(String, unique=True, nullable=False)
    price = Column(Float, nullable=False)
    old_price = Column(Float)
    lowest_price = Column(Float)
    highest_price = Column(Float)
    last_checked = Column(DateTime, default=datetime.now)
