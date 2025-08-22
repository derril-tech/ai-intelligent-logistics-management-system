"""
Pydantic schemas for user data validation
"""

from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime
from enum import Enum


class UserRole(str, Enum):
    """User role enumeration"""
    ADMIN = "admin"
    PLANNER = "planner"
    DISPATCHER = "dispatcher"
    DRIVER = "driver"
    VIEWER = "viewer"


class UserBase(BaseModel):
    """Base user schema"""
    email: EmailStr
    name: str = Field(..., min_length=1, max_length=255)
    role: UserRole = UserRole.VIEWER
    is_active: bool = True


class UserCreate(UserBase):
    """Schema for creating a new user"""
    password: str = Field(..., min_length=8, max_length=128)
    account_id: str = Field(..., min_length=1, max_length=36)


class UserUpdate(BaseModel):
    """Schema for updating user data"""
    email: Optional[EmailStr] = None
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    role: Optional[UserRole] = None
    is_active: Optional[bool] = None
    mfa_enabled: Optional[bool] = None


class UserInDB(UserBase):
    """Schema for user data in database"""
    id: str
    account_id: str
    is_verified: bool
    mfa_enabled: bool
    last_login: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class UserResponse(UserBase):
    """Schema for user response (excluding sensitive data)"""
    id: str
    account_id: str
    is_verified: bool
    mfa_enabled: bool
    last_login: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class UserLogin(BaseModel):
    """Schema for user login"""
    email: EmailStr
    password: str


class UserLoginResponse(BaseModel):
    """Schema for login response"""
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    expires_in: int
    user: UserResponse


class UserPasswordChange(BaseModel):
    """Schema for password change"""
    current_password: str
    new_password: str = Field(..., min_length=8, max_length=128)


class UserPasswordReset(BaseModel):
    """Schema for password reset request"""
    email: EmailStr


class UserPasswordResetConfirm(BaseModel):
    """Schema for password reset confirmation"""
    token: str
    new_password: str = Field(..., min_length=8, max_length=128)


class UserMFAEnable(BaseModel):
    """Schema for enabling MFA"""
    mfa_code: str = Field(..., min_length=6, max_length=6)


class UserMFADisable(BaseModel):
    """Schema for disabling MFA"""
    mfa_code: str = Field(..., min_length=6, max_length=6)
    password: str


class UserProfile(BaseModel):
    """Schema for user profile"""
    id: str
    email: str
    name: str
    role: UserRole
    account_id: str
    is_verified: bool
    mfa_enabled: bool
    last_login: Optional[datetime] = None
    created_at: datetime

    class Config:
        from_attributes = True
