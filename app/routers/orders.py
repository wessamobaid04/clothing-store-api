from fastapi import APIRouter, HTTPException
from typing import List
from bson import ObjectId
from datetime import datetime
from models import OrderModel, OrderResponse, UserOrderResponse
from database import order_collection  # Assume you have a database connection

router = APIRouter()

# Utility function to convert MongoDB object to Pydantic model for OrderResponse
def order_serializer(order: dict) -> OrderResponse:
    order_response = OrderResponse(
        id=str(order["_id"]),
        user_id=order["user_id"],
        items=order["items"],
        total_amount=order["total_amount"],
        status=order["status"],
        created_at=order["created_at"],
        updated_at=order["updated_at"]
    )
    return order_response

def serialize_document(document):
    if "_id" in document:
        document["_id"] = str(document["_id"])
    return document

# Create a new order
@router.post("/orders/", response_model=OrderResponse)
def create_order(order: OrderModel):
    # Create order dictionary for MongoDB
    order_dict = order.dict()
    order_dict["created_at"] = datetime.now()
    order_dict["updated_at"] = datetime.now()

    # Insert the order into MongoDB
    result = order_collection.insert_one(order_dict)
    order_dict["_id"] = result.inserted_id  # Add MongoDB generated ID to the order

    return order_serializer(order_dict)

# Get all orders
@router.get("/orders/")
async def get_orders():
    orders = []
    async for order in order_collection.find():
        orders.append(serialize_document(order))
    return orders

# Get a single order by ID
@router.get("/orders/{order_id}", response_model=OrderResponse)
def get_order(order_id: str):
    order = order_collection.find_one({"_id": ObjectId(order_id)})
    
    # If order not found, raise an exception
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    
    return order_serializer(order)

# Update an order by ID
@router.put("/orders/{order_id}", response_model=OrderResponse)
def update_order(order_id: str, updated_order: OrderModel):
    updated_order_dict = updated_order.dict(exclude_unset=True)
    updated_order_dict["updated_at"] = datetime.now()

    # Update the order in MongoDB
    result = order_collection.update_one(
        {"_id": ObjectId(order_id)}, {"$set": updated_order_dict}
    )
    
    # If no order was updated, raise an exception
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Order not found")
    
    # Fetch the updated order from MongoDB
    order = order_collection.find_one({"_id": ObjectId(order_id)})
    return order_serializer(order)

# Delete an order by ID
@router.delete("/orders/{order_id}")
def delete_order(order_id: str):
    result = order_collection.delete_one({"_id": ObjectId(order_id)})
    
    # If no order was deleted, raise an exception
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Order not found")
    
    return {"message": "Order deleted successfully"}

# Get orders for a specific user
@router.get("/users/{user_id}/orders", response_model=List[UserOrderResponse])
def get_user_orders(user_id: str):
    # Retrieve orders by user_id
    orders = list(order_collection.find({"user_id": user_id}))
    if not orders:
        raise HTTPException(status_code=404, detail="No orders found for this user")

    # Return the user-specific order response
    return [
        UserOrderResponse(
            order_id=str(order["_id"]),
            items=order["items"],
            total_amount=order["total_amount"],
            status=order["status"],
            created_at=order["created_at"],
            updated_at=order["updated_at"]
        )
        for order in orders
    ]
