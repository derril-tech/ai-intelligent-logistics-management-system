"""
Authentication service for FreightPilot IQ
"""

from sqlalchemy.orm import Session
from passlib.context import CryptContext
from jose import JWTError, jwt
from datetime import datetime, timedelta
from typing import Optional
import uuid

from app.core.config import settings
from app.models.user import User
from app.schemas.user import UserLoginResponse, UserResponse

# Password hashing context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


class AuthService:
    """
    Authentication service for user management
    """
    
    def __init__(self, db: Session):
        self.db = db
    
    def verify_password(self, plain_password: str, hashed_password: str) -> bool:
        """
        Verify password against hash
        """
        return pwd_context.verify(plain_password, hashed_password)
    
    def get_password_hash(self, password: str) -> str:
        """
        Hash password
        """
        return pwd_context.hash(password)
    
    def create_access_token(self, data: dict, expires_delta: Optional[timedelta] = None) -> str:
        """
        Create JWT access token
        """
        to_encode = data.copy()
        if expires_delta:
            expire = datetime.utcnow() + expires_delta
        else:
            expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
        
        to_encode.update({"exp": expire})
        encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
        return encoded_jwt
    
    def create_refresh_token(self, data: dict) -> str:
        """
        Create JWT refresh token
        """
        to_encode = data.copy()
        expire = datetime.utcnow() + timedelta(hours=settings.REFRESH_TOKEN_EXPIRE_HOURS)
        to_encode.update({"exp": expire, "type": "refresh"})
        encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
        return encoded_jwt
    
    def verify_token(self, token: str) -> Optional[dict]:
        """
        Verify JWT token
        """
        try:
            payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
            return payload
        except JWTError:
            return None
    
    def get_user_by_email(self, email: str) -> Optional[User]:
        """
        Get user by email
        """
        return self.db.query(User).filter(User.email == email).first()
    
    def get_user_by_id(self, user_id: str) -> Optional[User]:
        """
        Get user by ID
        """
        return self.db.query(User).filter(User.id == user_id).first()
    
    async def authenticate_user(self, email: str, password: str) -> UserLoginResponse:
        """
        Authenticate user with email and password
        """
        user = self.get_user_by_email(email)
        if not user:
            raise ValueError("Invalid credentials")
        
        if not self.verify_password(password, user.hashed_password):
            raise ValueError("Invalid credentials")
        
        if not user.is_active:
            raise ValueError("User account is disabled")
        
        # Update last login
        user.last_login = datetime.utcnow()
        self.db.commit()
        
        # Create tokens
        access_token = self.create_access_token(data={"sub": user.id})
        refresh_token = self.create_refresh_token(data={"sub": user.id})
        
        return UserLoginResponse(
            access_token=access_token,
            refresh_token=refresh_token,
            token_type="bearer",
            expires_in=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,
            user=UserResponse.from_orm(user)
        )
    
    async def refresh_token(self, refresh_token: str) -> UserLoginResponse:
        """
        Refresh access token using refresh token
        """
        payload = self.verify_token(refresh_token)
        if not payload or payload.get("type") != "refresh":
            raise ValueError("Invalid refresh token")
        
        user_id = payload.get("sub")
        if not user_id:
            raise ValueError("Invalid refresh token")
        
        user = self.get_user_by_id(user_id)
        if not user or not user.is_active:
            raise ValueError("User not found or inactive")
        
        # Create new tokens
        access_token = self.create_access_token(data={"sub": user.id})
        new_refresh_token = self.create_refresh_token(data={"sub": user.id})
        
        return UserLoginResponse(
            access_token=access_token,
            refresh_token=new_refresh_token,
            token_type="bearer",
            expires_in=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,
            user=UserResponse.from_orm(user)
        )
    
    async def get_current_user(self, token: str) -> UserResponse:
        """
        Get current user from access token
        """
        payload = self.verify_token(token)
        if not payload:
            raise ValueError("Invalid access token")
        
        user_id = payload.get("sub")
        if not user_id:
            raise ValueError("Invalid access token")
        
        user = self.get_user_by_id(user_id)
        if not user or not user.is_active:
            raise ValueError("User not found or inactive")
        
        return UserResponse.from_orm(user)
    
    async def logout(self, token: str) -> bool:
        """
        Logout user and invalidate token
        """
        # In a real implementation, you would add the token to a blacklist
        # For now, we'll just return success
        return True
    
    async def request_password_reset(self, email: str) -> bool:
        """
        Request password reset
        """
        user = self.get_user_by_email(email)
        if not user:
            # Don't reveal if user exists or not
            return True
        
        # TODO: Implement password reset email sending
        # For now, just return success
        return True
    
    async def confirm_password_reset(self, token: str, new_password: str) -> bool:
        """
        Confirm password reset with token
        """
        # TODO: Implement token verification and password reset
        # For now, just return success
        return True
    
    def create_user(self, email: str, password: str, name: str, account_id: str, role: str = "user") -> User:
        """
        Create a new user
        """
        # Check if user already exists
        existing_user = self.get_user_by_email(email)
        if existing_user:
            raise ValueError("User with this email already exists")
        
        # Create new user
        user = User(
            id=str(uuid.uuid4()),
            email=email,
            name=name,
            hashed_password=self.get_password_hash(password),
            role=role,
            account_id=account_id,
            is_active=True,
            is_verified=False
        )
        
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        
        return user
