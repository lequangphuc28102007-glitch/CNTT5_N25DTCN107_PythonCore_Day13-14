from sqlalchemy.orm import Session
from models.category import CategoryModel
from models.product import ProductModel


def delete_category(db: Session, category_id: int):
    category = db.query(CategoryModel).filter(CategoryModel.id == category_id).first()
    if not category:
        return False, "NOT_FOUND", 0

    product_count = db.query(ProductModel).filter(
        ProductModel.category_id == category_id
    ).count()

    if product_count > 0:
        return False, "HAS_PRODUCTS", product_count

    db.delete(category)
    db.commit()
    return True, None, 0