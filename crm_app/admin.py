"""
Django admin configuration for CRM models.
"""

from django.contrib import admin
from .models import Company, Contact, Deal, Activity, Task, Pipeline


@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ['name', 'industry', 'status', 'email', 'owner', 'created_at']
    list_filter = ['status', 'industry', 'created_at']
    search_fields = ['name', 'email', 'industry']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'industry', 'status', 'description')
        }),
        ('Contact Information', {
            'fields': ('website', 'phone', 'email')
        }),
        ('Address', {
            'fields': ('address', 'city', 'state', 'country', 'postal_code')
        }),
        ('Business Details', {
            'fields': ('annual_revenue', 'employee_count')
        }),
        ('Assignment', {
            'fields': ('owner',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def get_queryset(self, request):
        """Filter companies based on user permissions."""
        qs = super().get_queryset(request)
        if not request.user.is_superuser:
            qs = qs.filter(owner=request.user)
        return qs


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'job_title', 'company', 'email', 'owner', 'created_at']
    list_filter = ['company', 'created_at']
    search_fields = ['first_name', 'last_name', 'email', 'company__name']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Basic Information', {
            'fields': ('first_name', 'last_name', 'title', 'job_title', 'company')
        }),
        ('Contact Information', {
            'fields': ('email', 'phone', 'mobile')
        }),
        ('Address', {
            'fields': ('address', 'city', 'state', 'country', 'postal_code')
        }),
        ('Social Media', {
            'fields': ('linkedin_url', 'twitter_handle')
        }),
        ('Notes', {
            'fields': ('notes',)
        }),
        ('Assignment', {
            'fields': ('owner',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def get_queryset(self, request):
        """Filter contacts based on user permissions."""
        qs = super().get_queryset(request)
        if not request.user.is_superuser:
            qs = qs.filter(owner=request.user)
        return qs


@admin.register(Deal)
class DealAdmin(admin.ModelAdmin):
    list_display = ['title', 'company', 'amount', 'status', 'stage', 'probability', 'expected_close_date']
    list_filter = ['status', 'stage', 'expected_close_date']
    search_fields = ['title', 'company__name']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Deal Information', {
            'fields': ('title', 'company', 'contact', 'description')
        }),
        ('Financial Details', {
            'fields': ('amount', 'currency')
        }),
        ('Status', {
            'fields': ('status', 'stage', 'probability')
        }),
        ('Dates', {
            'fields': ('expected_close_date', 'actual_close_date')
        }),
        ('Assignment', {
            'fields': ('owner',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def get_queryset(self, request):
        """Filter deals based on user permissions."""
        qs = super().get_queryset(request)
        if not request.user.is_superuser:
            qs = qs.filter(owner=request.user)
        return qs


@admin.register(Activity)
class ActivityAdmin(admin.ModelAdmin):
    list_display = ['subject', 'activity_type', 'company', 'contact', 'assigned_to', 'due_date']
    list_filter = ['activity_type', 'created_at', 'completed']
    search_fields = ['subject', 'description', 'company__name', 'contact__first_name']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Activity Information', {
            'fields': ('activity_type', 'subject', 'description')
        }),
        ('Relations', {
            'fields': ('company', 'contact', 'deal')
        }),
        ('Assignment', {
            'fields': ('assigned_to',)
        }),
        ('Completion', {
            'fields': ('due_date', 'completed', 'completed_at')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ['title', 'priority', 'assigned_to', 'due_date', 'completed']
    list_filter = ['priority', 'due_date', 'completed']
    search_fields = ['title', 'description']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Task Information', {
            'fields': ('title', 'description', 'priority')
        }),
        ('Relations', {
            'fields': ('company', 'contact', 'deal')
        }),
        ('Assignment', {
            'fields': ('assigned_to', 'created_by')
        }),
        ('Completion', {
            'fields': ('due_date', 'completed', 'completed_at')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Pipeline)
class PipelineAdmin(admin.ModelAdmin):
    list_display = ['name', 'owner', 'created_at']
    search_fields = ['name', 'description']
    readonly_fields = ['created_at', 'updated_at']
