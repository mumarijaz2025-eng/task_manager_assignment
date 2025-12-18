# models/user.py
from uuid import UUID, uuid4
from datetime import datetime
from pydantic import BaseModel, Field

class User(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    username: str
    hashed_password: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)