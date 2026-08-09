from fastapi import FastAPI
from database import engine, Base
from router import product_router, order_router, category_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="E-commerce API System",
    version="1.0.0"
)

app.include_router(product_router.router)
app.include_router(order_router.router)
app.include_router(category_router.router)