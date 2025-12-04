# app/controllers/order_controller.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.services.order_service import create_order, get_order, get_all_orders, update_order, delete_order
from app.utilities.database import get_db
from app.models.OrderRequest import OrderRequest, OrderUpdate

router = APIRouter(prefix="/orders", tags=["Orders"])

@router.post("/")
def create_order_api(order: OrderRequest, db: Session = Depends(get_db)): # Depends here is DI like @Autowired in Spring ....
    return create_order(db, order.item_name, order.quantity, order.price)

@router.get("/{order_id}")
def get_order_api(order_id: int, db: Session = Depends(get_db)):
    order = get_order(db, order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order

@router.get("/")
def get_all_orders_api(db: Session = Depends(get_db)):
    return get_all_orders(db)

@router.put("/update/{order_id}")
def update_order_api(order_id: int, update_data: OrderUpdate, db: Session = Depends(get_db)):
    updated = update_order(
        db,
        order_id,
        item_name=update_data.item_name,
        quantity=update_data.quantity,
        price=update_data.price
    )

    if not updated:
        raise HTTPException(status_code=404, detail="Order not found")

    return {
        "success": True,
        "message": "Order updated successfully",
        "order": updated
    }


@router.delete("/{order_id}")
def delete_order_api(order_id: int, db: Session = Depends(get_db)):
    order = delete_order(db, order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return {"message": "Order deleted successfully"}
