"""Pydantic schemas for request/response validation.
"""

from typing import List, Optional
from pydantic import BaseModel, EmailStr

class ItemBase(BaseModel):
    name: str
    description: Optional[str] = None
    quantity: int = 0
    in_stock: bool = True

class ItemCreate(ItemBase):
    pass

class ItemUpdate(ItemBase):
    pass

class ItemInDBBase(ItemBase):
    id: int
    owner_id: int

    class Config:
        orm_mode = True

class Item(ItemInDBBase):
    pass

class UserBase(BaseModel):
    username: str
    email: EmailStr

class UserCreate(UserBase):
    password: str

class UserUpdate(UserBase):
    password: Optional[str] = None

class UserInDBBase(UserBase):
    id: int
    is_active: bool

    class Config:
        orm_mode = True

class User(UserInDBBase):
    items: List[Item] = []
