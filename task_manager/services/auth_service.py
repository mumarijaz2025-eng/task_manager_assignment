# services/auth_service.py
from uuid import UUID, uuid4
from typing import Dict
from fastapi import HTTPException, status
from models.user import User
from schemas.auth import UserCreate, UserResponse

class AuthService:
    # Simulating a database with a dictionary
    _users_db: Dict[str, User] = {}
    _tokens_db: Dict[str, UUID] = {}

    def __init__(self):
        self.users = AuthService._users_db
        self.tokens = AuthService._tokens_db

    async def register_user(self, user_data: UserCreate) -> UserResponse:
        if user_data.username in self.users:
            raise HTTPException(status_code=400, detail="Username already registered")
        
        # Reverse string as 'fake' hashing per assignment instructions
        fake_hashed = user_data.password[::-1]
        
        new_user = User(
            id=uuid4(),
            username=user_data.username,
            hashed_password=fake_hashed
        )
        self.users[new_user.username] = new_user
        return UserResponse.model_validate(new_user)

    async def authenticate_user(self, username: str, password: str) -> str:
        user = self.users.get(username)
        if not user or user.hashed_password != password[::-1]:
            raise HTTPException(status_code=401, detail="Invalid credentials")
        
        token = str(uuid4())
        self.tokens[token] = user.id
        return token

    async def get_current_user(self, token: str) -> User:
        user_id = self.tokens.get(token)
        if not user_id:
            raise HTTPException(status_code=401, detail="Invalid token")
        
        # Find user by ID
        for user in self.users.values():
            if user.id == user_id:
                return user
        raise HTTPException(status_code=401, detail="User not found")

def get_auth_service() -> AuthService:
    return AuthService()