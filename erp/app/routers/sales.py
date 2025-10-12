from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List

from .. import models
from ..database import get_db

router = APIRouter(prefix="/sales", tags=["sales"])


class OrderLineCreate(BaseModel):
    product_id: int
    quantity: int


class OrderCreate(BaseModel):
    customer_name: str
    lines: List[OrderLineCreate]


@router.post("/orders")
def create_order(order: OrderCreate, db: Session = Depends(get_db)):
    customer = db.query(models.Customer).filter_by(name=order.customer_name).first()
    if not customer:
        customer = models.Customer(name=order.customer_name)
        db.add(customer)
        db.flush()

    new_order = models.Order(customer_id=customer.id)
    total = 0
    for line in order.lines:
        product = db.query(models.Product).get(line.product_id)
        item_price = product.price * line.quantity
        total += item_price
        new_order.lines.append(
            models.OrderLine(product_id=product.id, quantity=line.quantity, price=product.price)
        )
        product.quantity -= line.quantity
        db.add(models.InventoryMove(product_id=product.id, change=-line.quantity, reason="sale", order=new_order))

    new_order.total = total
    db.add(new_order)
    db.add(models.JournalEntry(order=new_order, description="Sale", amount=total))
    db.commit()
    db.refresh(new_order)
    return {"order_id": new_order.id, "total": new_order.total}
