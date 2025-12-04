# app/models/order.py
from sqlalchemy import Column, Integer, String, Float
from app.utilities.database import Base

class Order(Base):
    __tablename__ = "orders2"

    id = Column(Integer, primary_key=True, index=True)
    item_name = Column(String(100), nullable=False)
    quantity = Column(Integer, nullable=False)
    price = Column(Float, nullable=False)
