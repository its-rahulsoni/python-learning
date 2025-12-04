# app/services/order_service.py
from sqlalchemy.orm import Session
from app.models.order import Order

# CREATE
def create_order(db: Session, item_name: str, quantity: int, price: float):
    order = Order(item_name=item_name, quantity=quantity, price=price)
    db.add(order)
    db.commit()
    db.refresh(order)
    return order

# READ
def get_order(db: Session, order_id: int):
    return db.query(Order).filter(Order.id == order_id).first()

def get_all_orders(db: Session):
    return db.query(Order).all()

def update_order(db: Session, order_id: int, item_name: str = None, quantity: int = None, price: float = None):
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        return None  # Caller handles 404 response

    if item_name is not None:
        order.item_name = item_name
    if quantity is not None:
        order.quantity = quantity
    if price is not None:
        order.price = price

    db.commit()
    db.refresh(order)
    return order

# DELETE
def delete_order(db: Session, order_id: int):
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        return None
    db.delete(order)
    db.commit()
    return order
