from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import Optional

from database import get_db
from response import standard_response
from schemas.product import ProductCreate, ProductUpdate, ProductResponse
from service import product_service

router = APIRouter(prefix="/products", tags=["Products"])

@router.get("")
def get_products(
    category_id: Optional[int] = None,
    search: Optional[str] = None,
    db: Session = Depends(get_db)
):
    products = product_service.get_products(db, category_id, search)
    data = [ProductResponse.model_validate(p).model_dump() for p in products]
    return standard_response(
        status_code=status.HTTP_200_OK,
        message="Lấy danh sách sản phẩm thành công",
        data=data
    )

@router.post("")
def create_product(payload: ProductCreate, db: Session = Depends(get_db)):
    product, err = product_service.create_product(db, payload)
    if err == "PRODUCT_CODE_EXISTS":
        return standard_response(
            status_code=status.HTTP_400_BAD_REQUEST,
            error="Bad Request",
            message=f"Product code '{payload.product_code}' đã tồn tại trong hệ thống."
        )
    if err == "CATEGORY_NOT_FOUND":
        return standard_response(
            status_code=status.HTTP_404_NOT_FOUND,
            error="Not Found",
            message=f"Category với ID {payload.category_id} không tồn tại."
        )

    return standard_response(
        status_code=status.HTTP_201_CREATED,
        message="Thêm mới sản phẩm thành công",
        data=ProductResponse.model_validate(product).model_dump()
    )

@router.put("/{product_id}")
def update_product(product_id: int, payload: ProductUpdate, db: Session = Depends(get_db)):
    product = product_service.update_product(db, product_id, payload)
    if not product:
        return standard_response(
            status_code=status.HTTP_404_NOT_FOUND,
            error="Not Found",
            message=f"Sản phẩm với ID {product_id} không tồn tại."
        )

    return standard_response(
        status_code=status.HTTP_200_OK,
        message="Cập nhật sản phẩm thành công",
        data=ProductResponse.model_validate(product).model_dump()
    )