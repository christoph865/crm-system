"""
Common configuration and utilities for the CRM application.
"""

from datetime import datetime, timedelta
from decimal import Decimal


class CRMConfig:
    """CRM Application Configuration."""

    # Deal statuses and stages
    DEAL_STATUSES = {
        'qualified': 'Qualified Lead',
        'proposal': 'Proposal Sent',
        'negotiation': 'In Negotiation',
        'closed_won': 'Closed - Won',
        'closed_lost': 'Closed - Lost',
    }

    DEAL_STAGES = {
        'lead': 'Lead',
        'opportunity': 'Opportunity',
        'proposal': 'Proposal Sent',
        'negotiation': 'Negotiation',
        'closed': 'Closed Deal',
    }

    # Company statuses
    COMPANY_STATUSES = {
        'prospect': 'Prospect',
        'customer': 'Active Customer',
        'inactive': 'Inactive',
    }

    # Activity types
    ACTIVITY_TYPES = {
        'email': 'Email',
        'call': 'Phone Call',
        'meeting': 'Meeting',
        'note': 'Note',
        'task': 'Task',
    }

    # Task priorities
    TASK_PRIORITIES = {
        'low': 'Low Priority',
        'medium': 'Medium Priority',
        'high': 'High Priority',
        'urgent': 'Urgent',
    }

    # Pagination
    ITEMS_PER_PAGE = 20

    # Default currency
    DEFAULT_CURRENCY = 'USD'


class DealAnalytics:
    """Analytics calculations for deals."""

    @staticmethod
    def calculate_pipeline_value(deals):
        """Calculate total pipeline value from deals."""
        total = Decimal('0.00')
        for deal in deals:
            if deal.status in ['qualified', 'proposal', 'negotiation']:
                expected_revenue = (deal.amount * Decimal(str(deal.probability))) / Decimal('100')
                total += expected_revenue
        return total

    @staticmethod
    def calculate_win_rate(deals):
        """Calculate win rate from closed deals."""
        closed_deals = deals.filter(status__in=['closed_won', 'closed_lost'])
        if closed_deals.count() == 0:
            return 0
        won_deals = deals.filter(status='closed_won').count()
        return round((won_deals / closed_deals.count()) * 100, 2)

    @staticmethod
    def get_deals_by_stage(deals):
        """Group deals by stage with statistics."""
        from django.db.models import Count, Sum, F
        
        stage_stats = deals.values('stage').annotate(
            count=Count('id'),
            total_value=Sum('amount'),
            avg_probability=Sum(F('probability')) / Count('id')
        ).order_by('-count')
        return stage_stats

    @staticmethod
    def get_overdue_deals(deals):
        """Get deals with past expected close dates."""
        from django.utils import timezone
        return deals.filter(
            expected_close_date__lt=timezone.now().date(),
            status__in=['qualified', 'proposal', 'negotiation']
        )

    @staticmethod
    def forecast_revenue(deals):
        """Forecast revenue based on probability-weighted deals."""
        forecast = Decimal('0.00')
        for deal in deals:
            if deal.status not in ['closed_lost', 'closed_won']:
                expected = (deal.amount * Decimal(str(deal.probability))) / Decimal('100')
                forecast += expected
        return forecast


class ContactsAnalytics:
    """Analytics calculations for contacts."""

    @staticmethod
    def get_contacts_by_company(contacts):
        """Group contacts by company."""
        from django.db.models import Count
        return contacts.values('company').annotate(
            contact_count=Count('id')
        ).order_by('-contact_count')

    @staticmethod
    def get_contacts_without_email(contacts):
        """Get contacts missing email addresses."""
        return contacts.filter(email__isnull=True) | contacts.filter(email='')

    @staticmethod
    def get_contacts_by_job_title(contacts):
        """Group contacts by job title."""
        from django.db.models import Count
        return contacts.exclude(job_title='').values('job_title').annotate(
            count=Count('id')
        ).order_by('-count')


class TasksAnalytics:
    """Analytics calculations for tasks."""

    @staticmethod
    def get_overdue_tasks(tasks):
        """Get tasks past their due date."""
        from django.utils import timezone
        return tasks.filter(
            due_date__lt=timezone.now(),
            completed=False
        )

    @staticmethod
    def get_tasks_by_priority(tasks):
        """Group tasks by priority."""
        from django.db.models import Count
        return tasks.filter(completed=False).values('priority').annotate(
            count=Count('id')
        ).order_by('priority')

    @staticmethod
    def get_completion_rate(tasks):
        """Calculate task completion rate."""
        total_tasks = tasks.count()
        if total_tasks == 0:
            return 0
        completed_tasks = tasks.filter(completed=True).count()
        return round((completed_tasks / total_tasks) * 100, 2)


# Email notification templates
EMAIL_TEMPLATES = {
    'deal_reminder': {
        'subject': 'Deal Follow-up Reminder: {deal_title}',
        'body': 'Reminder to follow up on deal: {deal_title} for {company_name}',
    },
    'task_reminder': {
        'subject': 'Upcoming Task: {task_title}',
        'body': 'You have a task due: {task_title} on {due_date}',
    },
    'activity_log': {
        'subject': 'Activity Log Update',
        'body': 'New activity recorded: {activity_subject}',
    },
}
