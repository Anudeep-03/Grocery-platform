from fastapi import APIRouter, Depends, HTTPException, status
from .models import User, UserCreate, UserUpdate, UserRole
from .auth import verify_token, check_role
from common.cache_client import cache

router = APIRouter()

# In-memory database for demonstration (would be replaced by actual DB in later phases)
USERS_DB = {}

@router.post("/users/register", status_code=status.HTTP_201_CREATED)
async def register_user(user_data: UserCreate):
    # Simulate generating a unique userId (in real case, this comes from Okta/DB)
    import uuid
    user_id = str(uuid.uuid4())

    # Check if email already exists
    if any(u.email == user_data.email for u in USERS_DB.values()):
        raise HTTPException(status_code=400, detail="Email already registered")

    new_user = User(
        userId=user_id,
        name=user_data.name,
        email=user_data.email,
        phone=user_data.phone,
        address=user_data.address,
        role=user_data.role
    )
    USERS_DB[user_id] = new_user
    return {"message": "User registered successfully", "userId": user_id}

@router.get("/users/{userId}", response_model=User)
async def get_user(userId: str, current_user: dict = Depends(verify_token)):
    # Only ADMINs or the user themselves can access a profile
    if current_user["sub"] != userId and current_user["role"] != "ADMIN":
        raise HTTPException(status_code=403, detail="Not authorized to view this profile")

    # 1. Try to get from cache
    cache_key = f"user:{userId}"
    cached_user = cache.get(cache_key)
    if cached_user:
        print(f"CACHE HIT: User {userId}")
        return cached_user

    # 2. If not in cache, get from DB
    print(f"CACHE MISS: User {userId}")
    if userId not in USERS_DB:
        raise HTTPException(status_code=404, detail="User not found")

    user = USERS_DB[userId]

    # 3. Store in cache
    cache.set(cache_key, user.dict(), ttl=3600)
    return user

@router.put("/users/{userId}", response_model=User)
async def update_user(userId: str, update_data: UserUpdate, current_user: dict = Depends(verify_token)):
    if current_user["sub"] != userId and current_user["role"] != "ADMIN":
        raise HTTPException(status_code=403, detail="Not authorized to update this profile")

    if userId not in USERS_DB:
        raise HTTPException(status_code=404, detail="User not found")

    user = USERS_DB[userId]
    updated_user_data = user.dict()

    # Only update fields that were provided
    for key, value in update_data.dict(exclude_unset=True).items():
        updated_user_data[key] = value

    updated_user = User(**updated_user_data)
    USERS_DB[userId] = updated_user

    # 4. INVALDIATE CACHE: User profile updated, cached data is stale.
    cache.delete(f"user:{userId}")

    return updated_user
