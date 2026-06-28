from fastapi import APIRouter, HTTPException, status
from .models import Product, ProductCreate, ProductUpdate
from .database import db
from bson import ObjectId
from common.cache_client import cache

router = APIRouter()

@router.post("/inventory/add", status_code=status.HTTP_201_CREATED)
async def add_product(product: ProductCreate):
    import uuid
    product_id = str(uuid.uuid4())

    new_product = Product(
        productId=product_id,
        **product.dict()
    )

    await db.db.products.insert_one(new_product.dict())
    return {"message": "Product added successfully", "productId": product_id}

@router.get("/inventory/products")
async def list_products():
    products = []
    cursor = db.db.products.find()
    async for document in cursor:
        products.append(document)
    return products

@router.get("/inventory/{productId}")
async def get_product(productId: str):
    # 1. Try to get from cache
    cache_key = f"prod:{productId}"
    cached_prod = cache.get(cache_key)
    if cached_prod:
        print(f"CACHE HIT: Product {productId}")
        return cached_prod

    # 2. If not in cache, get from MongoDB
    print(f"CACHE MISS: Product {productId}")
    product = await db.db.products.find_one({"productId": productId})
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    # 3. Store in cache for future requests (TTL: 1 hour)
    cache.set(cache_key, product, ttl=3600)
    return product

@router.put("/inventory/update")
async def update_product(productId: str, update_data: ProductUpdate):
    # Implementation of update would go here.
    # Crucial step: Invalidate cache
    cache.delete(f"prod:{productId}")
    pass

@router.post("/inventory/reserve")
async def reserve_inventory(productId: str, quantity: int):
    """
    Business Logic:
    1. Check product availability
    2. Reduce quantity if available
    3. Return success or failure
    """
    product = await db.db.products.find_one({"productId": productId})
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    if product["quantityAvailable"] < quantity:
        raise HTTPException(status_code=400, detail="Insufficient inventory")

    # Atomic update: reduce quantity only if it's still >= requested quantity
    result = await db.db.products.update_one(
        {"productId": productId, "quantityAvailable": {"$gte": quantity}},
        {"$inc": {"quantityAvailable": -quantity}}
    )

    if result.modified_count == 0:
        raise HTTPException(status_code=400, detail="Inventory changed during processing")

    # 4. INVALDIATE CACHE: The quantity has changed, cached data is now stale.
    cache.delete(f"prod:{productId}")

    return {"message": "Inventory reserved successfully"}
