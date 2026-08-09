from sqlalchemy.orm import Session, joinedload
from models.order import OrderModel, OrderItemModel
from models.product import ProductModel
from schemas.order import OrderCreate


def create_order(db: Session, payload: OrderCreate):
    try:
        total_order_amount = 0.0
        order_items_to_create = []

        new_order = OrderModel(customer_name=payload.customer_name, total_amount=0.0)
        db.add(new_order)
        db.flush()

        for item in payload.items:
            product = db.query(ProductModel).filter(ProductModel.id == item.product_id).first()
            if not product:
                db.rollback()
                return None, f"PRODUCT_NOT_FOUND:{item.product_id}"

            if product.stock_quantity < item.quantity:
                db.rollback()
                return None, f"OUT_OF_STOCK:{product.name}:{product.stock_quantity}"

            item_total = product.price * item.quantity
            total_order_amount += item_total
            product.stock_quantity -= item.quantity

            order_item = OrderItemModel(
                order_id=new_order.id,
                product_id=product.id,
                quantity=item.quantity,
                unit_price=product.price,
                total_price=item_total
            )
            order_items_to_create.append(order_item)

        new_order.total_amount = total_order_amount
        db.add_all(order_items_to_create)
        db.commit()
        db.refresh(new_order)
        return new_order, None

    except Exception as e:
        db.rollback()
        raise e


def get_order_by_id(db: Session, order_id: int):
    return db.query(OrderModel).options(
        joinedload(OrderModel.items).joinedload(OrderItemModel.product)
    ).filter(OrderModel.id == order_id).first()