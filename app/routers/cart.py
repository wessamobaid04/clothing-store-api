from fastapi import APIRouter, HTTPException ,Depends
from typing import List,Optional
from models import CartModel, CartItem
from database import cart_collection  # Assume you have a MongoDB collection for carts

router = APIRouter()
def get_current_user(user_id: Optional[str] = None):
    if user_id is None:
        raise HTTPException(status_code=400, detail="User ID is required")
    return {"user_id": user_id}

# Get the cart for the user
@router.get("/cart/", response_model=CartModel)
async def get_cart(user_id: str):
    cart = await cart_collection.find_one({"user_id": user_id})  # Use find_one to get the cart
    if cart is None:
        raise HTTPException(status_code=404, detail="Cart not found")
    return cart  # Return the cart data
# Add an item to the cart
@router.post("/cart/")
async def add_to_cart(item: CartItem, user_id: str):
    cart = await cart_collection.find_one({"user_id": user_id})
    
    if not cart:
        # Create a new cart if it doesn't exist
        cart = CartModel(user_id=user_id, items=[])
    
    # Check if the item already exists in the cart
    for cart_item in cart.items:
        if cart_item.product_id == item.product_id:
            cart_item.quantity += item.quantity  # Update quantity
            break
    else:
        cart.items.append(item)  # Add new item

    await cart_collection.update_one({"user_id": user_id}, {"$set": cart.dict()}, upsert=True)
    return {"message": "Item added to cart"}

# Remove an item from the cart
@router.delete("/cart/{product_id}")
async def remove_from_cart(product_id: str, user_id: str):
    cart = await cart_collection.find_one({"user_id": user_id})
    
    if not cart:
        raise HTTPException(status_code=404, detail="Cart not found")

    # Remove the item from the cart
    cart.items = [item for item in cart.items if item.product_id != product_id]
    
    await cart_collection.update_one({"user_id": user_id}, {"$set": cart.dict()})
    return {"message": "Item removed from cart"}

# Clear the cart
@router.delete("/cart/")
async def clear_cart(user_id: str):
    await cart_collection.delete_one({"user_id": user_id})
    return {"message": "Cart cleared"}
