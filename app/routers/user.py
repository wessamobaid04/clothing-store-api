import bcrypt
from fastapi import APIRouter, HTTPException
from typing import List
from bson import ObjectId
from passlib.context import CryptContext
from models import UserModel, UserResponse
from database import user_collection  # Assume you have a database connection
from app.auth.auth import hash_password

not_f = "User  not found"

# Initialize the password context for hashing passwords
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

router = APIRouter()

# Utility function to convert MongoDB object to Pydantic model
# Utility function to convert MongoDB object to Pydantic model
def user_serializer(user: dict) -> UserResponse:
    return UserResponse(
        id=str(user["_id"]),
        username=user["username"],
        phone_number=user["phone_number"],
        email=user["email"],
        address=user["address"],
        role=user["role"]
    )
# Get all users
@router.get("/users/")
async def get_users():
    users_cursor = user_collection.find()  # Get the cursor
    users = await users_cursor.to_list(length=None)  # Convert cursor to list
    return [user_serializer(user) for user in users]  # Serialize the users
# Get a single user by ID
@router.get("/users/{user_id}", response_model=UserResponse)
async def get_user(user_id: str):
    user = await user_collection.find_one({"_id": ObjectId(user_id)})
    
    if not user:
        raise HTTPException(status_code=404, detail=not_f)
    
    return user_serializer(user)

# Update a user by ID
@router.put("/users/{user_id}", response_model=UserResponse)
async def update_user(user_id: str, updated_user: UserModel):
    updated_user_dict = updated_user.dict(exclude_unset=True)
    
    if "password" in updated_user_dict:
        updated_user_dict["password"] = hash_password(updated_user_dict["password"])
    
    result = await user_collection.update_one(
        {"_id": ObjectId(user_id)}, {"$set": updated_user_dict}
    )
    
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail=not_f)
    
    user = await user_collection.find_one({"_id": ObjectId(user_id)})
    return user_serializer(user)

# Delete a user by ID
@router.delete("/users/{user_id}")
async def delete_user(user_id: str):
    result = await user_collection.delete_one({"_id": ObjectId(user_id)})
    
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail=not_f)
    
    return {"message": "User  deleted successfully"}