from fastapi import APIRouter, Depends
from app.auth.auth import oauth2_scheme

# Dummy blacklist (in-memory example)
blacklisted_tokens = set()

router = APIRouter()

# Logout route (simple token blacklist)
@router.post("/logout")
def logout(token: str = Depends(oauth2_scheme)):
    # Add the token to the blacklist (in real scenarios, you might use a DB or cache like Redis)
    blacklisted_tokens.add(token)
    return {"msg": "Logged out successfully"}
