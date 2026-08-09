from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from database import get_db
from response import standard_response
from schemas.order import OrderCreate
from service import order_service

router = APIRouter(prefix="/orders", tags=["Orders"])

@router.post("")
def create_order(payload: OrderCreate, db: Session = Depends(get_db)):
    order, err = order_service.create_order(db, payload)
    if err:
        if err.startswith("PRODUCT_NOT_FOUND"):
            p_id = err.split(":")[1]
            return standard_response(
                status_code=status.HTTP_404_NOT_FOUND,
                error="Not Found",
                message=f"Sản phẩm ID {p_id} không tồn tại."
            )
        if err.startswith("OUT_OF_STOCK"):
            _, name, stock = err.split(":")
            return standard_response(
                status_code=status.HTTP_400_BAD_REQUEST,
                error="Out of Stock",
                message=f"Sản phẩm '{name}' không đủ tồn kho (Còn lại: {stock})."
            )

    items_data = [
        {
            "id": item.id,
            "product_id": item.product_id,
            "product_name": item.product.name if item.product else "N/A",
            "quantity": item.quantity,
            "unit_price": item.unit_price,
            "total_price": item.total_price
        }
        for item in order.items
    ]

    return standard_response(
        status_code=status.HTTP_201_CREATED,
        message="Tạo đơn hàng thành công",
        data={
            "id": order.id,
            "customer_name": order.customer_name,
            "total_amount": order.total_amount,
            "items": items_data
        }
    )

@router.get("/{order_id}")
def get_order_detail(order_id: int, db: Session = Depends(get_db)):
    order = order_service.get_order_by_id(db, order_id)
    if not order:
        return standard_response(
            status_code=status.HTTP_404_NOT_FOUND,
            error="Not Found",
            message=f"Đơn hàng với ID {order_id} không tồn tại."
        )

    items_data = [
        {
            "id": item.id,
            "product_id": item.product_id,
            "product_name": item.product.name if item.product else "N/A",
            "quantity": item.quantity,
            "unit_price": item.unit_price,
            "total_price": item.total_price
        }
        for item in order.items
    ]

    return standard_response(
        status_code=status.HTTP_200_OK,
        message="Lấy chi tiết đơn hàng thành công",
        data={
            "id": order.id,
            "customer_name": order.customer_name,
            "total_amount": order.total_amount,
            "items": items_data
        }
    )