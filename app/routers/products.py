from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status

from app.database import products_db, next_id
from app.dependencies import verify_api_key
from app.schemas import ProductCreate, ProductOut

router = APIRouter(
    prefix="/products",
    tags=["Products"],
    dependencies=[Depends(verify_api_key)],
)


# CREATE
@router.post("", response_model=ProductOut, status_code=status.HTTP_201_CREATED)
def create_product(product: ProductCreate):
    product_id = next_id()
    record = {"id": product_id, **product.model_dump()}
    products_db[product_id] = record
    return record


# READ ALL (+ filter + pagination)
@router.get("", response_model=List[ProductOut])
def list_products(
    category: Optional[str] = None,
    min_price: float = Query(default=0, ge=0),
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100),
):
    items = list(products_db.values())
    if category:
        items = [p for p in items if p["category"] == category]
    items = [p for p in items if p["price"] >= min_price]
    return items[skip : skip + limit]


# READ ONE
@router.get("/{product_id}", response_model=ProductOut)
def get_product(product_id: int):
    product = products_db.get(product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


# UPDATE
@router.put("/{product_id}", response_model=ProductOut)
def update_product(product_id: int, product: ProductCreate):
    if product_id not in products_db:
        raise HTTPException(status_code=404, detail="Product not found")
    record = {"id": product_id, **product.model_dump()}
    products_db[product_id] = record
    return record


# DELETE
@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(product_id: int):
    if product_id not in products_db:
        raise HTTPException(status_code=404, detail="Product not found")
    del products_db[product_id]
    