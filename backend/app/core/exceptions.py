"""
Custom exceptions for FreightPilot IQ
"""

from fastapi import HTTPException, status
from typing import Any, Dict, Optional


class FreightPilotException(Exception):
    """Base exception for FreightPilot IQ"""
    
    def __init__(
        self,
        message: str,
        error_code: str = None,
        status_code: int = status.HTTP_500_INTERNAL_SERVER_ERROR,
        details: Dict[str, Any] = None
    ):
        self.message = message
        self.error_code = error_code
        self.status_code = status_code
        self.details = details or {}
        super().__init__(self.message)


class AuthenticationError(FreightPilotException):
    """Authentication related errors"""
    
    def __init__(self, message: str = "Authentication failed", details: Dict[str, Any] = None):
        super().__init__(
            message=message,
            error_code="AUTH_ERROR",
            status_code=status.HTTP_401_UNAUTHORIZED,
            details=details
        )


class AuthorizationError(FreightPilotException):
    """Authorization related errors"""
    
    def __init__(self, message: str = "Insufficient permissions", details: Dict[str, Any] = None):
        super().__init__(
            message=message,
            error_code="AUTHZ_ERROR",
            status_code=status.HTTP_403_FORBIDDEN,
            details=details
        )


class ValidationError(FreightPilotException):
    """Validation related errors"""
    
    def __init__(self, message: str = "Validation failed", details: Dict[str, Any] = None):
        super().__init__(
            message=message,
            error_code="VALIDATION_ERROR",
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            details=details
        )


class NotFoundError(FreightPilotException):
    """Resource not found errors"""
    
    def __init__(self, resource: str = "Resource", details: Dict[str, Any] = None):
        super().__init__(
            message=f"{resource} not found",
            error_code="NOT_FOUND",
            status_code=status.HTTP_404_NOT_FOUND,
            details=details
        )


class ConflictError(FreightPilotException):
    """Resource conflict errors"""
    
    def __init__(self, message: str = "Resource conflict", details: Dict[str, Any] = None):
        super().__init__(
            message=message,
            error_code="CONFLICT",
            status_code=status.HTTP_409_CONFLICT,
            details=details
        )


class RateLimitError(FreightPilotException):
    """Rate limiting errors"""
    
    def __init__(self, message: str = "Rate limit exceeded", details: Dict[str, Any] = None):
        super().__init__(
            message=message,
            error_code="RATE_LIMIT",
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            details=details
        )


class ExternalServiceError(FreightPilotException):
    """External service errors"""
    
    def __init__(self, service: str, message: str = "External service error", details: Dict[str, Any] = None):
        super().__init__(
            message=f"{service}: {message}",
            error_code="EXTERNAL_SERVICE_ERROR",
            status_code=status.HTTP_502_BAD_GATEWAY,
            details=details
        )


class DatabaseError(FreightPilotException):
    """Database related errors"""
    
    def __init__(self, message: str = "Database error", details: Dict[str, Any] = None):
        super().__init__(
            message=message,
            error_code="DATABASE_ERROR",
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            details=details
        )


class AIProcessingError(FreightPilotException):
    """AI/ML processing errors"""
    
    def __init__(self, message: str = "AI processing error", details: Dict[str, Any] = None):
        super().__init__(
            message=message,
            error_code="AI_PROCESSING_ERROR",
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            details=details
        )


def handle_freightpilot_exception(exc: FreightPilotException) -> HTTPException:
    """Convert FreightPilotException to HTTPException"""
    return HTTPException(
        status_code=exc.status_code,
        detail={
            "error": exc.error_code,
            "message": exc.message,
            "details": exc.details
        }
    )
