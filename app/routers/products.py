from fastapi import APIRouter, HTTPException
from bson import ObjectId
from typing import List
from database import products_collection
from models import ProductModel, ProductResponse

router = APIRouter()
not_f = "Product not found"

# Utility function to convert MongoDB object to Pydantic model
def product_serializer(product: dict) -> ProductResponse:
    return ProductResponse(
        id=str(product["_id"]),
        name=product["name"],
        category=product["category"],
        type=product["type"],
        price=product["price"],
        description=product["description"],
        stock=product["stock"],
        size=product["size"],
        color=product["color"],
        pic=product["pic"],
    )

# Fetch products by category
@router.get("/products/category/{category}", response_model=List[ProductResponse])
async def get_products_by_category(category: str):
    products = await products_collection.find({"category": category}).to_list(length=None)
    if not products:
        raise HTTPException(status_code=404, detail="No products found in this category")
    return [product_serializer(product) for product in products]

# Create a new product
@router.post("/products/", response_model=ProductResponse)
async def create_product(product: ProductModel):
    new_product = product.dict()
    result = await products_collection.insert_one(new_product)
    new_product["_id"] = result.inserted_id
    return product_serializer(new_product)

@router.get("/products/", response_model=List[ProductResponse])
async def get_products():
    products = await products_collection.find().to_list(length=None)  # Use async cursor
    return [product_serializer(product) for product in products]

@router.get("/products/{product_id}", response_model=ProductResponse)
async def get_product(product_id: str):
    product = await products_collection.find_one({"_id": ObjectId(product_id)})  # Use async
    if not product:
        raise HTTPException(status_code=404, detail=not_f)
    return product_serializer(product)

@router.put("/products/{product_id}", response_model=ProductResponse)
async def update_product(product_id: str, updated_product: ProductModel):
    result = await products_collection.update_one(
        {"_id": ObjectId(product_id)}, {"$set": updated_product.dict()}
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail=not_f)
    product = await products_collection.find_one({"_id": ObjectId(product_id)})  # Use async
    return product_serializer(product)

@router.delete("/products/{product_id}")
async def delete_product(product_id: str):
    result = await products_collection.delete_one({"_id": ObjectId(product_id)})  # Use async
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail=not_f)
    return {"message": "Product deleted successfully"}
