"""
Role-Based Access Control (RBAC) for CRM application.
Defines user roles and their permissions.
"""

from django.contrib.auth.models import User, Group, Permission
from django.contrib.contenttypes.models import ContentType
from django.db import models


# Role definitions
ROLES = {
    'admin': {
        'description': 'Administrator - Full access to all features',
        'permissions': [
            'add_company', 'change_company', 'delete_company', 'view_company',
            'add_contact', 'change_contact', 'delete_contact', 'view_contact',
            'add_deal', 'change_deal', 'delete_deal', 'view_deal',
            'add_activity', 'change_activity', 'delete_activity', 'view_activity',
            'add_task', 'change_task', 'delete_task', 'view_task',
            'add_user', 'change_user', 'delete_user', 'view_user',
            'view_reports', 'export_data', 'manage_settings',
        ]
    },
    'manager': {
        'description': 'Manager - Can manage team and view reports',
        'permissions': [
            'add_company', 'change_company', 'view_company',
            'add_contact', 'change_contact', 'view_contact',
            'add_deal', 'change_deal', 'view_deal',
            'add_activity', 'change_activity', 'view_activity',
            'add_task', 'change_task', 'view_task',
            'view_user',
            'view_reports', 'export_data',
        ]
    },
    'sales_rep': {
        'description': 'Sales Representative - Can manage own deals and contacts',
        'permissions': [
            'view_company',
            'add_contact', 'change_contact', 'view_contact',
            'add_deal', 'change_deal', 'view_deal',
            'add_activity', 'change_activity', 'view_activity',
            'add_task', 'change_task', 'view_task',
        ]
    },
    'viewer': {
        'description': 'Viewer - Read-only access',
        'permissions': [
            'view_company',
            'view_contact',
            'view_deal',
            'view_activity',
            'view_task',
        ]
    },
}


def setup_roles():
    """
    Initialize all roles and their permissions in the database.
    Call this once during migration or setup.
    """
    from django.apps import apps
    
    # Get all models
    models_to_include = ['company', 'contact', 'deal', 'activity', 'task']
    
    for role_name, role_config in ROLES.items():
        # Get or create group
        group, created = Group.objects.get_or_create(name=role_name)
        
        if created:
            print(f"Created role: {role_name}")
        
        # Clear existing permissions
        group.permissions.clear()
        
        # Add permissions
        for perm_codename in role_config['permissions']:
            # Parse codename (e.g., 'view_company')
            parts = perm_codename.split('_', 1)
            if len(parts) == 2:
                action, model = parts
            else:
                continue
            
            # Find the permission
            try:
                permission = Permission.objects.get(
                    codename=perm_codename,
                    content_type__app_label='crm_app'
                )
                group.permissions.add(permission)
            except Permission.DoesNotExist:
                print(f"Permission not found: {perm_codename}")
        
        print(f"Configured permissions for role: {role_name}")


def assign_role_to_user(user, role_name):
    """
    Assign a role to a user.
    
    Args:
        user: User object
        role_name: Name of the role (admin, manager, sales_rep, viewer)
    
    Returns:
        bool: True if successful, False otherwise
    """
    if role_name not in ROLES:
        raise ValueError(f"Invalid role: {role_name}")
    
    # Remove user from all roles first
    user.groups.clear()
    
    # Get the group
    group = Group.objects.get(name=role_name)
    
    # Add user to group
    user.groups.add(group)
    
    return True


def get_user_role(user):
    """
    Get the primary role for a user.
    
    Args:
        user: User object
    
    Returns:
        str: Role name, or None if user has no role
    """
    groups = user.groups.all().values_list('name', flat=True)
    if groups:
        return groups[0]  # Return first role (primary role)
    return None


def has_role(user, role_name):
    """
    Check if user has a specific role.
    
    Args:
        user: User object
        role_name: Name of the role to check
    
    Returns:
        bool: True if user has the role
    """
    return user.groups.filter(name=role_name).exists()


def has_permission(user, permission_codename):
    """
    Check if user has a specific permission.
    
    Args:
        user: User object
        permission_codename: Codename of the permission (e.g., 'view_company')
    
    Returns:
        bool: True if user has the permission
    """
    if user.is_superuser:
        return True
    
    return user.has_perm(f'crm_app.{permission_codename}')


class RoleBasedPermissionMixin:
    """
    Mixin for views to enforce role-based permissions.
    """
    
    required_role = None  # Override this in subclass
    required_permission = None  # Override this in subclass
    
    def check_permissions(self, request):
        """Check if user has required role/permission."""
        if self.required_role and not has_role(request.user, self.required_role):
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied(f"This action requires '{self.required_role}' role")
        
        if self.required_permission and not has_permission(request.user, self.required_permission):
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied(f"You don't have permission to perform this action")


class UserOwnsObjectPermission:
    """
    Permission class to check if user owns the object.
    """
    
    def has_object_permission(self, request, view, obj):
        """
        Check if the object belongs to the user.
        """
        # Allow admin
        if request.user.is_superuser:
            return True
        
        # Check if user is the owner
        if hasattr(obj, 'owner'):
            return obj.owner == request.user
        
        # Check if user created it
        if hasattr(obj, 'created_by'):
            return obj.created_by == request.user
        
        # Check if user is assigned to it
        if hasattr(obj, 'assigned_to'):
            return obj.assigned_to == request.user
        
        return False


class ObjectLevelPermissionMixin:
    """
    Mixin to add object-level permissions to views.
    """
    
    def get_queryset(self):
        """Filter queryset to only objects the user has access to."""
        queryset = super().get_queryset()
        
        if self.request.user.is_superuser:
            return queryset
        
        # Filter by owner
        if hasattr(queryset.model, 'owner'):
            queryset = queryset.filter(owner=self.request.user)
        elif hasattr(queryset.model, 'created_by'):
            queryset = queryset.filter(created_by=self.request.user)
        elif hasattr(queryset.model, 'assigned_to'):
            queryset = queryset.filter(assigned_to=self.request.user)
        
        return queryset
