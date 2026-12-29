import traceback
from fastapi import APIRouter, HTTPException, status
from pymongo.errors import DuplicateKeyError
from app.auth.auth import hash_password
from models import UserModel, UserResponse
from database import user_collection

ise = "Internal Server Error"
router = APIRouter()

# Test MongoDB connection
async def test_mongo_connection():
    try:
        await user_collection.find_one()  # Test the connection
    except Exception:
        raise HTTPException(status_code=500, detail="Database connection failed.")

# Serialize the user object for a response
def user_serializer(user: dict) -> UserResponse:
    # Create the response model and omit the password
    user_response = UserResponse(
        id=str(user["_id"]),
        username=user["username"],
        phone_number=user["phone_number"],
        email=user["email"],
        address=user["address"],
        role=user["role"]
    )
    return user_response
# Handle user creation and insert into the database
async def handle_user_creation(user: UserModel, user_collection):
    """
    Handles the creation of a new user in the database.

    Args:
        user (UserModel): The user data to be created.
        user_collection: The MongoDB collection object.

    Returns:
        dict: The serialized user object with the inserted ID.

    Raises:
        HTTPException: If there is a duplicate email or other errors occur.
    """
    try:
        # Hash the user's password before saving
        hashed_password = hash_password(user.password)
        user.password = hashed_password

        # Convert the Pydantic model to a dictionary and insert into the DB
        new_user = user.model_dump()
        result = await user_collection.insert_one(new_user)
        new_user["_id"] = result.inserted_id

        # Return the serialized user response
        return user_serializer(new_user)

    except DuplicateKeyError:
        raise HTTPException(status_code=400, detail="A user with this email already exists.")

# User Registration Endpoint

@router.post("/register", status_code=status.HTTP_201_CREATED)
async def create_user(user: UserModel):
    # Hash the user's password
    user.password = hash_password(user.password)

    # Convert the Pydantic model to a dictionary
    new_user = user.dict()
    
    try:
        # Insert the user into the MongoDB collection
        result = await user_collection.insert_one(new_user)  # Await the asynchronous operation

        # Add the MongoDB generated ID to the user response
        new_user["_id"] = str(result.inserted_id)  # Convert ObjectId to string

        return new_user
    except DuplicateKeyError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="A user with this email or username already exists.",
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred.",
        )