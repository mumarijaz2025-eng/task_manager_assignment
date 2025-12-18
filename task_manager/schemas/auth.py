# schemas/auth.py
from uuid import UUID
from pydantic import BaseModel, Field

class UserCreate(BaseModel):
    username: str = Field(min_length=4)
    password: str = Field(min_length=8)

class UserResponse(BaseModel):
    id: UUID
    username: str
    
    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"