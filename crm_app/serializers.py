"""
Serializers for the CRM application REST API.
"""

from rest_framework import serializers
from .models import Company, Contact, Deal, Activity, Task, Pipeline


class CompanySerializer(serializers.ModelSerializer):
    """Serializer for Company model."""
    owner_username = serializers.CharField(source='owner.username', read_only=True)

    class Meta:
        model = Company
        fields = [
            'id', 'name', 'industry', 'status', 'website', 'phone', 'email',
            'address', 'city', 'state', 'country', 'postal_code', 'annual_revenue',
            'employee_count', 'description', 'owner', 'owner_username',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at', 'owner']


class ContactSerializer(serializers.ModelSerializer):
    """Serializer for Contact model."""
    owner_username = serializers.CharField(source='owner.username', read_only=True)
    full_name = serializers.CharField(read_only=True)
    company_name = serializers.CharField(source='company.name', read_only=True)

    class Meta:
        model = Contact
        fields = [
            'id', 'first_name', 'last_name', 'full_name', 'title', 'job_title',
            'company', 'company_name', 'email', 'phone', 'mobile', 'address',
            'city', 'state', 'country', 'postal_code', 'linkedin_url',
            'twitter_handle', 'notes', 'owner', 'owner_username',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at', 'owner', 'full_name']


class DealSerializer(serializers.ModelSerializer):
    """Serializer for Deal model."""
    owner_username = serializers.CharField(source='owner.username', read_only=True)
    company_name = serializers.CharField(source='company.name', read_only=True)
    contact_full_name = serializers.CharField(source='contact.full_name', read_only=True)
    expected_revenue = serializers.DecimalField(read_only=True, max_digits=15, decimal_places=2)

    class Meta:
        model = Deal
        fields = [
            'id', 'title', 'company', 'company_name', 'contact', 'contact_full_name',
            'amount', 'currency', 'status', 'stage', 'probability', 'expected_revenue',
            'expected_close_date', 'actual_close_date', 'description', 'owner',
            'owner_username', 'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at', 'owner', 'expected_revenue']


class ActivitySerializer(serializers.ModelSerializer):
    """Serializer for Activity model."""
    assigned_to_username = serializers.CharField(source='assigned_to.username', read_only=True)
    company_name = serializers.CharField(source='company.name', read_only=True)
    contact_full_name = serializers.CharField(source='contact.full_name', read_only=True)

    class Meta:
        model = Activity
        fields = [
            'id', 'activity_type', 'subject', 'description', 'company',
            'company_name', 'contact', 'contact_full_name', 'deal',
            'assigned_to', 'assigned_to_username', 'due_date', 'completed',
            'completed_at', 'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']


class TaskSerializer(serializers.ModelSerializer):
    """Serializer for Task model."""
    assigned_to_username = serializers.CharField(source='assigned_to.username', read_only=True)
    created_by_username = serializers.CharField(source='created_by.username', read_only=True)
    company_name = serializers.CharField(source='company.name', read_only=True)
    contact_full_name = serializers.CharField(source='contact.full_name', read_only=True)

    class Meta:
        model = Task
        fields = [
            'id', 'title', 'description', 'priority', 'assigned_to',
            'assigned_to_username', 'company', 'company_name', 'contact',
            'contact_full_name', 'deal', 'due_date', 'completed', 'completed_at',
            'created_by', 'created_by_username', 'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']


class PipelineSerializer(serializers.ModelSerializer):
    """Serializer for Pipeline model."""
    owner_username = serializers.CharField(source='owner.username', read_only=True)
    total_value = serializers.DecimalField(read_only=True, max_digits=15, decimal_places=2)

    class Meta:
        model = Pipeline
        fields = [
            'id', 'name', 'description', 'owner', 'owner_username',
            'total_value', 'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at', 'owner', 'total_value']
