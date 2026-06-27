from enum import Enum
from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class UserRole(str, Enum):
    CUSTOMER = "CUSTOMER"
    ADMIN = "ADMIN"
    DELIVERY_AGENT = "DELIVERY_AGENT"

class UserBase(BaseModel):
    name: str
    email: EmailStr
    phone: str
    address: str
    role: UserRole = UserRole.CUSTOMER

class UserCreate(UserBase):
    password: str # In real Okta flow, password is handled by Okta, but we include it for the registration API

class UserUpdate(BaseModel):
    name: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None

class User(UserBase):
    userId: str
