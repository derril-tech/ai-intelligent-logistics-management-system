"""
Authentication endpoints for FreightPilot IQ
"""

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from typing import Optional

from app.core.database import get_db
from app.schemas.user import UserLogin, UserLoginResponse, UserResponse
from app.services.auth import AuthService

# Create router
router = APIRouter()

# Security scheme
security = HTTPBearer()


@router.post("/login", response_model=UserLoginResponse)
async def login(
    user_credentials: UserLogin,
    db: Session = Depends(get_db)
):
    """
    Authenticate user and return access/refresh tokens
    """
    try:
        auth_service = AuthService(db)
        result = await auth_service.authenticate_user(
            email=user_credentials.email,
            password=user_credentials.password
        )
        return result
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )


@router.post("/refresh")
async def refresh_token(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):
    """
    Refresh access token using refresh token
    """
    try:
        auth_service = AuthService(db)
        result = await auth_service.refresh_token(credentials.credentials)
        return result
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid refresh token"
        )


@router.post("/logout")
async def logout(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):
    """
    Logout user and invalidate tokens
    """
    try:
        auth_service = AuthService(db)
        await auth_service.logout(credentials.credentials)
        return {"message": "Successfully logged out"}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Logout failed"
        )


@router.get("/me", response_model=UserResponse)
async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):
    """
    Get current authenticated user information
    """
    try:
        auth_service = AuthService(db)
        user = await auth_service.get_current_user(credentials.credentials)
        return user
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid access token"
        )


@router.post("/password/reset")
async def request_password_reset(
    email: str,
    db: Session = Depends(get_db)
):
    """
    Request password reset
    """
    try:
        auth_service = AuthService(db)
        await auth_service.request_password_reset(email)
        return {"message": "Password reset email sent"}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Password reset request failed"
        )


@router.post("/password/reset/confirm")
async def confirm_password_reset(
    token: str,
    new_password: str,
    db: Session = Depends(get_db)
):
    """
    Confirm password reset with token
    """
    try:
        auth_service = AuthService(db)
        await auth_service.confirm_password_reset(token, new_password)
        return {"message": "Password reset successful"}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Password reset confirmation failed"
        )
