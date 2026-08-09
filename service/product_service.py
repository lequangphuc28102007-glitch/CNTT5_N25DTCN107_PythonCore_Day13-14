from sqlalchemy.orm import Session, joinedload
from typing import Optional, List
from models.product import ProductModel
from models.category import CategoryModel
from schemas.product import ProductCreate, ProductUpdate


def get_products(db: Session, category_id: Optional[int] = None, search: Optional[str] = None) -> List[ProductModel]:
    query = db.query(ProductModel).options(joinedload(ProductModel.category))
    if category_id:
        query = query.filter(ProductModel.category_id == category_id)
    if search:
        query = query.filter(ProductModel.name.ilike(f"%{search}%"))
    return query.all()


def create_product(db: Session, payload: ProductCreate):
    if db.query(ProductModel).filter(ProductModel.product_code == payload.product_code).first():
        return None, "PRODUCT_CODE_EXISTS"

    if not db.query(CategoryModel).filter(CategoryModel.id == payload.category_id).first():
        return None, "CATEGORY_NOT_FOUND"

    new_product = ProductModel(**payload.model_dump())
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product, None


def update_product(db: Session, product_id: int, payload: ProductUpdate):
    product = db.query(ProductModel).filter(ProductModel.id == product_id).first()
    if not product:
        return None

    update_data = payload.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(product, key, value)

    db.commit()
    db.refresh(product)
    return product