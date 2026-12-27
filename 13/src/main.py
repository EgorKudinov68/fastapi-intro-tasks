from fastapi import FastAPI

app = FastAPI()

# Временная база данных
product_list = []
product_id_counter = 1

# BEGIN (write your solution here)
from typing import Optional
from fastapi import HTTPException, Query, status
from pydantic import BaseModel, Field


class ProductSpecifications(BaseModel):
    size: str
    color: str
    material: str


class ProductCreate(BaseModel):
    name: str
    price: float = Field(gt=0)
    specifications: ProductSpecifications

class ProductUpdate(BaseModel):
    name: Optional[str] = None
    price: Optional[float] = Field(default=None, gt=0)
    specifications: Optional[ProductSpecifications] = None

class ProductResponse(BaseModel):
    id: int
    name: str
    price: float

class ProductDetailResponse(BaseModel):
    id: int
    name: str
    price: float
    specifications: ProductSpecifications


@app.post(
    "/products",
    response_model=ProductDetailResponse,
    status_code=status.HTTP_201_CREATED
)
def create_product(product: ProductCreate):
    global product_id_counter

    product_data = product.model_dump()
    product_data["id"] = product_id_counter

    product_list.append(product_data)
    product_id_counter += 1

    return product_data

@app.get("/products", response_model=list[ProductResponse])
def get_products(
    min_price: float = Query(default=0, ge=0)
):
    return [
        product
        for product in product_list
        if product["price"] >= min_price
    ]

@app.patch(
    "/products/{product_id}",
    response_model=ProductDetailResponse
)
def update_product(product_id: int, product: ProductUpdate):
    for existing_product in product_list:
        if existing_product["id"] == product_id:
            update_data = product.model_dump(exclude_unset=True)

            for key, value in update_data.items():
                existing_product[key] = value

            return existing_product

    raise HTTPException(
        status_code=404,
        detail="Product not found"
    )
# END
