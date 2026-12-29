from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, EmailStr
from app.auth.auth import create_access_token, verify_password
from database import user_collection  # Assume you have a database connection

router = APIRouter()

# Define a Pydantic model for the login request
class LoginRequest(BaseModel):
    email: EmailStr
    password: str

@router.post("/login")
async def login_user(login_request: LoginRequest):
    # Fetch user from the database using email
    user = await user_collection.find_one({"email": login_request.email})
    
    # Check if the user exists
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    
    # Verify password (ensure the password is hashed in the database)
    if not verify_password(login_request.password, user['password']):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

    # Create a new JWT token with user information
    token = create_access_token(data={"sub": user['email'], "role": user['role']})
    
    # Return the token in the response
    return {"access_token": token, "token_type": "bearer"}