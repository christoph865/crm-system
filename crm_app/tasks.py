"""
Celery tasks for asynchronous operations in CRM application.
Handles email notifications, data sync, and cleanup operations.
"""

import logging
from celery import shared_task
from django.core.mail import send_mail, EmailMultiAlternatives
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from django.conf import settings
from django.utils import timezone
from datetime import timedelta

from .models import Deal, Task, Activity, Company, Contact

logger = logging.getLogger(__name__)


@shared_task(bind=True, max_retries=3)
def send_email_notification(self, subject, recipient_email, template_name, context):
    """
    Send email notification asynchronously.
    
    Args:
        subject: Email subject
        recipient_email: Recipient's email address
        template_name: Template file to use
        context: Context data for template
    
    Retries: Up to 3 times on failure
    """
    try:
        # Render email template
        html_message = render_to_string(f'crm_app/emails/{template_name}.html', context)
        plain_message = strip_tags(html_message)
        
        # Create email
        email = EmailMultiAlternatives(
            subject=subject,
            body=plain_message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=[recipient_email]
        )
        email.attach_alternative(html_message, "text/html")
        
        # Send email
        email.send(fail_silently=False)
        
        logger.info(f"Email sent successfully to {recipient_email}")
        return {'status': 'success', 'email': recipient_email}
        
    except Exception as exc:
        logger.error(f"Error sending email to {recipient_email}: {str(exc)}")
        # Retry with exponential backoff
        raise self.retry(exc=exc, countdown=2 ** self.request.retries)


@shared_task
def send_daily_digest():
    """
    Send daily digest email to all users with pending tasks and activities.
    Scheduled to run daily at 9 AM.
    """
    from django.contrib.auth.models import User
    
    try:
        for user in User.objects.filter(is_active=True):
            # Get pending tasks
            pending_tasks = Task.objects.filter(
                assigned_to=user,
                completed=False,
                due_date__date__lte=timezone.now().date()
            )
            
            # Get recent activities
            recent_activities = Activity.objects.filter(
                assigned_to=user
            ).order_by('-created_at')[:10]
            
            # Get upcoming deals closing this week
            upcoming_deals = Deal.objects.filter(
                owner=user,
                expected_close_date__date__lte=timezone.now().date() + timedelta(days=7),
                status__in=['qualified', 'proposal', 'negotiation']
            )
            
            if pending_tasks.exists() or recent_activities.exists() or upcoming_deals.exists():
                context = {
                    'user': user,
                    'pending_tasks': pending_tasks,
                    'recent_activities': recent_activities,
                    'upcoming_deals': upcoming_deals,
                }
                
                send_email_notification.delay(
                    subject=f'Daily CRM Digest - {timezone.now().date()}',
                    recipient_email=user.email,
                    template_name='daily_digest',
                    context=context
                )
        
        logger.info("Daily digest emails queued successfully")
        
    except Exception as exc:
        logger.error(f"Error sending daily digests: {str(exc)}")


@shared_task
def send_task_reminder(task_id):
    """
    Send reminder email for a specific task.
    
    Args:
        task_id: ID of the task to send reminder for
    """
    try:
        task = Task.objects.get(id=task_id)
        
        if task.assigned_to and task.assigned_to.email:
            context = {
                'task': task,
                'user': task.assigned_to,
                'days_until_due': (task.due_date - timezone.now().date()).days,
            }
            
            send_email_notification.delay(
                subject=f'Task Reminder: {task.title}',
                recipient_email=task.assigned_to.email,
                template_name='task_reminder',
                context=context
            )
            
            logger.info(f"Task reminder sent for task {task_id}")
            
    except Task.DoesNotExist:
        logger.warning(f"Task {task_id} not found")


@shared_task
def send_deal_notification(deal_id, notification_type='created'):
    """
    Send notification when deal is created or updated.
    
    Args:
        deal_id: ID of the deal
        notification_type: Type of notification ('created', 'updated', 'closed')
    """
    try:
        deal = Deal.objects.select_related('owner', 'company').get(id=deal_id)
        
        if deal.owner and deal.owner.email:
            context = {
                'deal': deal,
                'user': deal.owner,
                'notification_type': notification_type,
            }
            
            subject_map = {
                'created': f'New Deal Created: {deal.title}',
                'updated': f'Deal Updated: {deal.title}',
                'closed': f'Deal Closed: {deal.title}',
                'approaching': f'Deal Approaching Close Date: {deal.title}',
            }
            
            send_email_notification.delay(
                subject=subject_map.get(notification_type, 'Deal Notification'),
                recipient_email=deal.owner.email,
                template_name='deal_notification',
                context=context
            )
            
            logger.info(f"Deal {notification_type} notification sent for deal {deal_id}")
            
    except Deal.DoesNotExist:
        logger.warning(f"Deal {deal_id} not found")


@shared_task
def cleanup_old_activities(days=90):
    """
    Clean up old activity records older than specified days.
    Scheduled to run daily at 2 AM.
    
    Args:
        days: Number of days to keep (default: 90)
    """
    try:
        cutoff_date = timezone.now() - timedelta(days=days)
        deleted_count, _ = Activity.objects.filter(
            created_at__lt=cutoff_date
        ).delete()
        
        logger.info(f"Cleaned up {deleted_count} old activities (older than {days} days)")
        return {'deleted_count': deleted_count}
        
    except Exception as exc:
        logger.error(f"Error cleaning up old activities: {str(exc)}")


@shared_task
def sync_external_data():
    """
    Sync data with external systems.
    Scheduled to run every 6 hours.
    Can be extended to integrate with external CRM, payment systems, etc.
    """
    try:
        logger.info("Starting external data sync")
        
        # Placeholder for external API calls
        # Example:
        # - Sync contacts from LinkedIn
        # - Update company data from business database
        # - Pull payment information
        
        logger.info("External data sync completed successfully")
        
    except Exception as exc:
        logger.error(f"Error syncing external data: {str(exc)}")


@shared_task
def calculate_deal_metrics():
    """
    Calculate and update deal metrics.
    Can be used for analytics and reporting.
    """
    try:
        from django.db.models import Count, Sum, Avg, F
        
        # Calculate win rate
        total_deals = Deal.objects.filter(status__in=['closed_won', 'closed_lost']).count()
        won_deals = Deal.objects.filter(status='closed_won').count()
        
        if total_deals > 0:
            win_rate = (won_deals / total_deals) * 100
            logger.info(f"Current win rate: {win_rate:.2f}%")
        
        # Calculate average deal size
        avg_deal_size = Deal.objects.filter(status='closed_won').aggregate(Avg('amount'))
        logger.info(f"Average deal size: {avg_deal_size}")
        
        # Calculate pipeline value
        pipeline_value = Deal.objects.filter(
            status__in=['qualified', 'proposal', 'negotiation']
        ).aggregate(total=Sum(F('amount') * F('probability') / 100))
        logger.info(f"Current pipeline value: {pipeline_value}")
        
        return {
            'win_rate': win_rate if total_deals > 0 else 0,
            'avg_deal_size': float(avg_deal_size['amount__avg']) if avg_deal_size['amount__avg'] else 0,
            'pipeline_value': float(pipeline_value['total']) if pipeline_value['total'] else 0,
        }
        
    except Exception as exc:
        logger.error(f"Error calculating deal metrics: {str(exc)}")
