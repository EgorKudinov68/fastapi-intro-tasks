from fastapi import FastAPI, status
from pydantic import BaseModel, ConfigDict, Field


app = FastAPI()

# Временная база данных
product_list = []
product_id_counter = 1

# BEGIN (write your solution here)
class ProductSpecifications(BaseModel):
    size: str = Field(..., min_length=1)
    color: str = Field(..., min_length=1)
    material: str = Field(..., min_length=1)

class ProductCreate(BaseModel):
    name: str = Field(..., min_length=1)
    price: float = Field(..., gt=0)
    specifications: ProductSpecifications

class Product(ProductCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)

@app.post("/product", status_code=status.HTTP_201_CREATED)
def create_product(product: ProductCreate):
    global product_id_counter

    new_product = Product(
        id=product_id_counter,
        name=product.name,
        price=product.price,
        specifications=product.specifications,
    )
    product_list.append(new_product)
    product_id_counter += 1

    return {
        "message": "Product added successfully",
        "product": new_product,
    }

@app.get("/products")
def get_products():
    return {"products": product_list}
# END
