from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from database import get_db
from response import standard_response
from service import catergory_service

router = APIRouter(prefix="/categories", tags=["Categories"])

@router.delete("/{category_id}")
def delete_category(category_id: int, db: Session = Depends(get_db)):
    success, err, count = catergory_service.delete_category(db, category_id)

    if err == "NOT_FOUND":
        return standard_response(
            status_code=status.HTTP_404_NOT_FOUND,
            error="Not Found",
            message=f"Danh mục ID {category_id} không tồn tại."
        )

    if err == "HAS_PRODUCTS":
        return standard_response(
            status_code=status.HTTP_400_BAD_REQUEST,
            error="Cannot Delete Category",
            message=f"Không thể xóa danh mục này do vẫn còn {count} sản phẩm đang liên kết."
        )

    return standard_response(
        status_code=status.HTTP_200_OK,
        message=f"Xóa danh mục thành công (ID: {category_id})",
        data=None
    )