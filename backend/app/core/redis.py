"""
Redis connection management for FreightPilot IQ
"""

import redis.asyncio as redis
from typing import Optional
import json
import logging

from .config import settings

logger = logging.getLogger(__name__)

# Global Redis client
redis_client: Optional[redis.Redis] = None


async def init_redis():
    """
    Initialize Redis connection
    """
    global redis_client
    try:
        redis_client = redis.from_url(
            settings.REDIS_URL,
            encoding="utf-8",
            decode_responses=True,
            max_connections=settings.REDIS_POOL_SIZE
        )
        
        # Test connection
        await redis_client.ping()
        logger.info("Redis connection established successfully")
    except Exception as e:
        logger.error(f"Failed to connect to Redis: {e}")
        raise


async def get_redis() -> redis.Redis:
    """
    Get Redis client instance
    """
    if redis_client is None:
        await init_redis()
    return redis_client


async def close_redis():
    """
    Close Redis connection
    """
    global redis_client
    if redis_client:
        await redis_client.close()
        redis_client = None


# Cache utilities
async def set_cache(key: str, value: any, expire: int = 3600):
    """
    Set cache value with expiration
    """
    try:
        client = await get_redis()
        if isinstance(value, (dict, list)):
            value = json.dumps(value)
        await client.setex(key, expire, value)
    except Exception as e:
        logger.error(f"Failed to set cache: {e}")


async def get_cache(key: str, default=None):
    """
    Get cache value
    """
    try:
        client = await get_redis()
        value = await client.get(key)
        if value is None:
            return default
        
        # Try to parse as JSON
        try:
            return json.loads(value)
        except json.JSONDecodeError:
            return value
    except Exception as e:
        logger.error(f"Failed to get cache: {e}")
        return default


async def delete_cache(key: str):
    """
    Delete cache value
    """
    try:
        client = await get_redis()
        await client.delete(key)
    except Exception as e:
        logger.error(f"Failed to delete cache: {e}")


async def clear_cache_pattern(pattern: str):
    """
    Clear cache by pattern
    """
    try:
        client = await get_redis()
        keys = await client.keys(pattern)
        if keys:
            await client.delete(*keys)
    except Exception as e:
        logger.error(f"Failed to clear cache pattern: {e}")


# Session utilities
async def set_session(session_id: str, user_data: dict, expire: int = 86400):
    """
    Set user session data
    """
    await set_cache(f"session:{session_id}", user_data, expire)


async def get_session(session_id: str):
    """
    Get user session data
    """
    return await get_cache(f"session:{session_id}")


async def delete_session(session_id: str):
    """
    Delete user session
    """
    await delete_cache(f"session:{session_id}")


# Rate limiting utilities
async def check_rate_limit(key: str, limit: int, window: int = 60):
    """
    Check rate limit for a key
    """
    try:
        client = await get_redis()
        current = await client.incr(key)
        if current == 1:
            await client.expire(key, window)
        return current <= limit
    except Exception as e:
        logger.error(f"Rate limit check failed: {e}")
        return True  # Allow request if rate limiting fails


async def get_rate_limit_remaining(key: str):
    """
    Get remaining requests for rate limit
    """
    try:
        client = await get_redis()
        current = await client.get(key)
        return int(current) if current else 0
    except Exception as e:
        logger.error(f"Failed to get rate limit remaining: {e}")
        return 0


# Health check
async def check_redis_connection():
    """
    Check if Redis connection is working
    """
    try:
        client = await get_redis()
        await client.ping()
        return True
    except Exception as e:
        logger.error(f"Redis connection check failed: {e}")
        return False
