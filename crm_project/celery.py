"""
Celery configuration for CRM project.
Handles asynchronous tasks like email notifications.
"""

import os
from celery import Celery
from celery.schedules import crontab

# Set the default Django settings module
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'crm_project.settings')

app = Celery('crm_project')

# Load configuration from Django settings using a namespace
app.config_from_object('django.conf:settings', namespace='CELERY')

# Auto-discover tasks from all registered Django apps
app.autodiscover_tasks()

# Celery Beat Schedule for periodic tasks
app.conf.beat_schedule = {
    'send-daily-digest': {
        'task': 'crm_app.tasks.send_daily_digest',
        'schedule': crontab(hour=9, minute=0),  # Every day at 9 AM
    },
    'cleanup-old-activities': {
        'task': 'crm_app.tasks.cleanup_old_activities',
        'schedule': crontab(hour=2, minute=0),  # Every day at 2 AM
    },
    'sync-external-data': {
        'task': 'crm_app.tasks.sync_external_data',
        'schedule': crontab(hour='*/6'),  # Every 6 hours
    },
}

# Celery Configuration
app.conf.update(
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
    timezone='UTC',
    enable_utc=True,
    task_track_started=True,
    task_time_limit=30 * 60,  # 30 minutes hard limit
    task_soft_time_limit=25 * 60,  # 25 minutes soft limit
    worker_prefetch_multiplier=4,
    worker_max_tasks_per_child=1000,
)


@app.task(bind=True)
def debug_task(self):
    """Debug task for testing Celery."""
    print(f'Request: {self.request!r}')
