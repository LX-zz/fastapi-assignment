from fastapi import APIRouter, HTTPException, Query
from typing import Optional, List
from app.database.mock_db import sample_products
from app.models.product import Product

router = APIRouter(tags=["products"])

@router.get("/product/{product_id}", response_model=Product)
async def get_product(product_id: int):
    for product in sample_products:
        if product["product_id"] == product_id:
            return product
    raise HTTPException(status_code=404, detail="Продукт не найден")

@router.get("/products/search", response_model=List[Product])
async def search_products(
    keyword: str = Query(..., description="Ключевое слово"),
    category: Optional[str] = Query(None, description="Категория"),
    limit: int = Query(10, ge=1, le=50)
):
    results = []
    for product in sample_products:
        if keyword.lower() in product["name"].lower():
            if category is None or product["category"].lower() == category.lower():
                results.append(product)
    return results[:limit]
