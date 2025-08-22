"""
Logging configuration for FreightPilot IQ
"""

import structlog
import logging
from typing import Any, Dict
from app.core.config import settings

# Configure structlog
structlog.configure(
    processors=[
        structlog.stdlib.filter_by_level,
        structlog.stdlib.add_logger_name,
        structlog.stdlib.add_log_level,
        structlog.stdlib.PositionalArgumentsFormatter(),
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.processors.StackInfoRenderer(),
        structlog.processors.format_exc_info,
        structlog.processors.UnicodeDecoder(),
        structlog.processors.JSONRenderer() if settings.ENVIRONMENT == "production" else structlog.dev.ConsoleRenderer(),
    ],
    context_class=dict,
    logger_factory=structlog.stdlib.LoggerFactory(),
    wrapper_class=structlog.stdlib.BoundLogger,
    cache_logger_on_first_use=True,
)

# Get logger
logger = structlog.get_logger()

def get_logger(name: str) -> structlog.BoundLogger:
    """Get a structured logger instance"""
    return structlog.get_logger(name)

def log_request(request_id: str, method: str, url: str, user_id: str = None) -> None:
    """Log incoming request"""
    logger.info(
        "incoming_request",
        request_id=request_id,
        method=method,
        url=url,
        user_id=user_id
    )

def log_response(request_id: str, status_code: int, response_time: float) -> None:
    """Log outgoing response"""
    logger.info(
        "outgoing_response",
        request_id=request_id,
        status_code=status_code,
        response_time=response_time
    )

def log_error(error: Exception, context: Dict[str, Any] = None) -> None:
    """Log error with context"""
    logger.error(
        "error_occurred",
        error_type=type(error).__name__,
        error_message=str(error),
        context=context or {}
    )

def log_business_event(event_type: str, entity_type: str, entity_id: str, user_id: str = None, **kwargs) -> None:
    """Log business events"""
    logger.info(
        "business_event",
        event_type=event_type,
        entity_type=entity_type,
        entity_id=entity_id,
        user_id=user_id,
        **kwargs
    )
