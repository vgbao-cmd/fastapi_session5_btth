from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

# Schema
class Product(BaseModel):
    name: str = Field(..., min_length=1)
    price: float = Field(..., ge=0)

# Database giả
products = [
    {"id": 1, "name": "Keyboard", "price": 500000},
    {"id": 2, "name": "Mouse", "price": 300000}
]


# CREATE
@app.post("/products")
def create_product(product: Product):

    new_product = {
        "id": len(products) + 1,
        "name": product.name,
        "price": product.price
    }

    products.append(new_product)

    return {
        "message": "Thêm sản phẩm thành công",
        "data": new_product
    }


# READ
@app.get("/products")
def get_products():
    return {
        "message": "Lấy danh sách thành công",
        "data": products
    }


# DELETE
@app.delete("/products/{product_id}")
def delete_product(product_id: int):

    for p in products:
        if p["id"] == product_id:
            products.remove(p)
            return {
                "message": "Xóa thành công"
            }

    raise HTTPException(
        status_code=404,
        detail="Product not found"
    )