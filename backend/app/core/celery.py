"""
Celery configuration for FreightPilot IQ
"""

from celery import Celery
from app.core.config import settings

# Create Celery instance
celery_app = Celery(
    "freightpilot_iq",
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL,
    include=[
        "app.tasks.route_optimization",
        "app.tasks.eta_prediction", 
        "app.tasks.notifications",
        "app.tasks.analytics",
        "app.tasks.ai_processing"
    ]
)

# Celery configuration
celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
    task_track_started=True,
    task_time_limit=30 * 60,  # 30 minutes
    task_soft_time_limit=25 * 60,  # 25 minutes
    worker_prefetch_multiplier=1,
    worker_max_tasks_per_child=1000,
    broker_connection_retry_on_startup=True,
)

# Task routing
celery_app.conf.task_routes = {
    "app.tasks.route_optimization.*": {"queue": "route_optimization"},
    "app.tasks.eta_prediction.*": {"queue": "eta_prediction"},
    "app.tasks.notifications.*": {"queue": "notifications"},
    "app.tasks.analytics.*": {"queue": "analytics"},
    "app.tasks.ai_processing.*": {"queue": "ai_processing"},
}

# Task annotations
celery_app.conf.task_annotations = {
    "app.tasks.route_optimization.optimize_route": {"rate_limit": "10/m"},
    "app.tasks.eta_prediction.predict_eta": {"rate_limit": "20/m"},
    "app.tasks.notifications.send_notification": {"rate_limit": "100/m"},
    "app.tasks.analytics.generate_report": {"rate_limit": "5/m"},
    "app.tasks.ai_processing.process_embedding": {"rate_limit": "50/m"},
}

if __name__ == "__main__":
    celery_app.start()
