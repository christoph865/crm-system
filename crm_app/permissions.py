"""
Permission classes and mixins for row-level access control.
"""
from django.contrib.auth.mixins import UserPassesTestMixin
from rest_framework import permissions
from crm_app.models import Company, Contact, Deal, Task, Activity


class UserOwnsObjectMixin(UserPassesTestMixin):
    """Mixin to ensure user can only access their own objects."""
    
    def test_func(self):
        """Check if user owns the object."""
        obj = self.get_object()
        # Check if object has owner field
        if hasattr(obj, 'owner'):
            return obj.owner == self.request.user
        # For contacts, check company owner
        elif hasattr(obj, 'company'):
            return obj.company.owner == self.request.user
        # For activities and tasks, check assigned_to or related object
        elif hasattr(obj, 'assigned_to'):
            return obj.assigned_to == self.request.user or \
                   (hasattr(obj, 'contact') and obj.contact and 
                    obj.contact.owner == self.request.user)
        return False
    
    def handle_no_permission(self):
        """Redirect or raise 403 error."""
        if self.request.is_ajax():
            from django.http import JsonResponse
            return JsonResponse({'error': 'Access denied'}, status=403)
        return super().handle_no_permission()


class IsOwnerOrReadOnly(permissions.BasePermission):
    """
    Custom permission to allow owners of an object to edit it.
    """

    def has_object_permission(self, request, view, obj):
        # Read permissions are allowed for any request
        if request.method in permissions.SAFE_METHODS:
            return has_access_to_object(request.user, obj)

        # Write permissions are only allowed to the owner
        if hasattr(obj, 'owner'):
            return obj.owner == request.user
        elif hasattr(obj, 'company'):
            return obj.company.owner == request.user
        elif hasattr(obj, 'assigned_to'):
            return obj.assigned_to == request.user

        return False


class IsAuthenticated(permissions.BasePermission):
    """
    Allow access only to authenticated users.
    """

    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated)


def has_access_to_object(user, obj):
    """
    Check if user has access to an object.
    Returns True if user owns the object or is related to it.
    """
    if hasattr(obj, 'owner'):
        return obj.owner == user
    elif hasattr(obj, 'company'):
        return obj.company.owner == user
    elif hasattr(obj, 'assigned_to'):
        return obj.assigned_to == user or \
               (hasattr(obj, 'contact') and obj.contact and 
                obj.contact.owner == user)
    return False


def filter_queryset_by_user(queryset, user):
    """
    Filter a queryset to only include objects the user has access to.
    """
    model = queryset.model
    
    if model == Company:
        return queryset.filter(owner=user)
    elif model == Contact:
        return queryset.filter(owner=user)
    elif model == Deal:
        return queryset.filter(owner=user)
    elif model == Task:
        # Tasks can be assigned to user or related to their contacts
        from django.db.models import Q
        return queryset.filter(
            Q(assigned_to=user) | 
            Q(created_by=user) |
            Q(contact__owner=user) |
            Q(company__owner=user)
        ).distinct()
    elif model == Activity:
        # Activities assigned to user or related to their contacts
        from django.db.models import Q
        return queryset.filter(
            Q(assigned_to=user) | 
            Q(contact__owner=user) |
            Q(company__owner=user)
        ).distinct()
    
    return queryset
