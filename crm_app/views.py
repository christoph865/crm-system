"""
Views for the CRM application.
"""

import logging
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.forms import AuthenticationForm
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.db.models import Q, Sum, Count, F
from django.utils import timezone
from datetime import timedelta
import json

from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework.permissions import IsAuthenticated

from .models import Company, Contact, Deal, Activity, Task, Pipeline
from .serializers import (
    CompanySerializer, ContactSerializer, DealSerializer,
    ActivitySerializer, TaskSerializer, PipelineSerializer
)
from .permissions import UserOwnsObjectMixin, IsOwnerOrReadOnly, filter_queryset_by_user
from .forms import CompanyForm, ContactForm, DealForm, TaskForm, ActivityForm

# Set up logging
logger = logging.getLogger(__name__)
logger.info("CRM views module loaded")



# ==================== Dashboard Views ====================

@login_required
def dashboard(request):
    """Main dashboard view with key metrics."""
    user = request.user
    logger.info(f"Dashboard accessed by user: {user.username}")
    
    # Get metrics for current user with optimizations
    companies = Company.objects.filter(owner=user).only('id', 'name', 'status')
    contacts = Contact.objects.filter(owner=user).select_related('company').only('id', 'first_name', 'last_name', 'email', 'company_id')
    deals = Deal.objects.filter(owner=user).select_related('company', 'contact').only('id', 'title', 'amount', 'probability', 'status', 'stage', 'company_id', 'contact_id', 'actual_close_date', 'expected_close_date')
    tasks = Task.objects.filter(assigned_to=user).select_related('contact', 'company', 'deal').only('id', 'title', 'priority', 'completed', 'due_date', 'contact_id', 'company_id', 'deal_id')
    
    # Calculate key metrics
    total_companies = companies.count()
    total_contacts = contacts.count()
    open_deals = deals.filter(status__in=['qualified', 'proposal', 'negotiation']).count()
    closed_deals = deals.filter(status__in=['closed_won', 'closed_lost']).count()
    
    # Revenue metrics
    total_pipeline_value = deals.filter(
        status__in=['qualified', 'proposal', 'negotiation']
    ).aggregate(
        total=Sum(F('amount') * F('probability') / 100)
    )['total'] or 0
    
    won_deals_revenue = deals.filter(status='closed_won').aggregate(
        total=Sum('amount')
    )['total'] or 0
    
    # Recent activities (optimized)
    recent_activities = Activity.objects.filter(
        Q(assigned_to=user) | Q(contact__owner=user)
    ).select_related('contact', 'deal').only('id', 'subject', 'activity_type', 'created_at', 'contact_id', 'deal_id').order_by('-created_at')[:10]
    
    # Upcoming tasks (optimized)
    upcoming_tasks = tasks.filter(
        completed=False,
        due_date__gte=timezone.now()
    ).order_by('due_date')[:10]
    
    # Deal stage breakdown for chart
    deal_stages = list(deals.values('stage').annotate(count=Count('id')).order_by('stage'))
    stage_labels = [stage.get('stage', 'unknown').title() for stage in deal_stages]
    stage_counts = [stage['count'] for stage in deal_stages]
    
    # Deal status breakdown for chart
    deal_status = list(deals.values('status').annotate(count=Count('id')))
    status_labels = [status.get('status', 'unknown').replace('_', ' ').title() for status in deal_status]
    status_counts = [status['count'] for status in deal_status]
    
    # Company status breakdown
    company_status = list(companies.values('status').annotate(count=Count('id')))
    company_labels = [comp.get('status', 'unknown').title() for comp in company_status]
    company_counts = [comp['count'] for comp in company_status]
    
    # Revenue chart data
    revenue_deals = deals.filter(actual_close_date__isnull=False).order_by('actual_close_date').values_list('title', 'amount')[:10]
    revenue_labels = [deal[0][:20] for deal in revenue_deals]
    revenue_values = [float(deal[1]) for deal in revenue_deals]
    
    context = {
        'total_companies': total_companies,
        'total_contacts': total_contacts,
        'open_deals': open_deals,
        'closed_deals': closed_deals,
        'total_pipeline_value': float(total_pipeline_value),
        'won_deals_revenue': float(won_deals_revenue),
        'recent_activities': recent_activities,
        'upcoming_tasks': upcoming_tasks,
        'deal_stages': deal_stages,
        # Chart data as JSON
        'stage_labels': json.dumps(stage_labels),
        'stage_counts': json.dumps(stage_counts),
        'status_labels': json.dumps(status_labels),
        'status_counts': json.dumps(status_counts),
        'company_labels': json.dumps(company_labels),
        'company_counts': json.dumps(company_counts),
        'revenue_labels': json.dumps(revenue_labels),
        'revenue_values': json.dumps(revenue_values),
    }
    
    return render(request, 'crm_app/dashboard.html', context)


# ==================== Company Views ====================

class CompanyListView(LoginRequiredMixin, ListView):
    """List all companies for the logged-in user."""
    model = Company
    template_name = 'crm_app/company_list.html'
    context_object_name = 'companies'
    paginate_by = 20

    def get_queryset(self):
        queryset = Company.objects.filter(owner=self.request.user).prefetch_related('contacts', 'deals', 'activities')
        logger.debug(f"User {self.request.user.username} viewing company list")
        
        # Filter by status if provided
        status_filter = self.request.GET.get('status')
        if status_filter:
            queryset = queryset.filter(status=status_filter)
            logger.debug(f"Applied status filter: {status_filter}")
        
        # Search by name or email
        search = self.request.GET.get('search')
        if search:
            queryset = queryset.filter(
                Q(name__icontains=search) |
                Q(email__icontains=search) |
                Q(industry__icontains=search)
            )
            logger.debug(f"Applied search filter: {search}")
        
        return queryset.order_by('-updated_at')


class CompanyDetailView(LoginRequiredMixin, UserOwnsObjectMixin, DetailView):
    """Display details of a specific company."""
    model = Company
    template_name = 'crm_app/company_detail.html'
    context_object_name = 'company'

    def get_queryset(self):
        return Company.objects.filter(owner=self.request.user).prefetch_related(
            'contacts', 'deals', 'activities'
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        company = self.get_object()
        context['contacts'] = company.contacts.all()
        context['deals'] = company.deals.all()
        context['activities'] = company.activities.all()[:10]
        return context


class CompanyCreateView(LoginRequiredMixin, CreateView):
    """Create a new company."""
    model = Company
    template_name = 'crm_app/company_form.html'
    form_class = CompanyForm
    success_url = reverse_lazy('company-list')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        response = super().form_valid(form)
        logger.info(f"Company '{form.instance.name}' created by user {self.request.user.username}")
        return response
    
    def form_invalid(self, form):
        logger.warning(f"Company form validation failed for user {self.request.user.username}: {form.errors}")
        return super().form_invalid(form)


class CompanyUpdateView(LoginRequiredMixin, UserOwnsObjectMixin, UpdateView):
    """Update an existing company."""
    model = Company
    template_name = 'crm_app/company_form.html'
    form_class = CompanyForm
    success_url = reverse_lazy('company-list')

    def get_queryset(self):
        return Company.objects.filter(owner=self.request.user)


class CompanyDeleteView(LoginRequiredMixin, UserOwnsObjectMixin, DeleteView):
    """Delete a company."""
    model = Company
    template_name = 'crm_app/company_confirm_delete.html'
    success_url = reverse_lazy('company-list')

    def get_queryset(self):
        return Company.objects.filter(owner=self.request.user)


# ==================== Contact Views ====================

class ContactListView(LoginRequiredMixin, ListView):
    """List all contacts for the logged-in user."""
    model = Contact
    template_name = 'crm_app/contact_list.html'
    context_object_name = 'contacts'
    paginate_by = 20

    def get_queryset(self):
        queryset = Contact.objects.filter(owner=self.request.user).select_related('company')
        
        # Search by name or email
        search = self.request.GET.get('search')
        if search:
            queryset = queryset.filter(
                Q(first_name__icontains=search) |
                Q(last_name__icontains=search) |
                Q(email__icontains=search) |
                Q(company__name__icontains=search)
            )
        
        # Filter by company
        company_id = self.request.GET.get('company')
        if company_id:
            queryset = queryset.filter(company_id=company_id)
        
        return queryset.order_by('-updated_at')


class ContactDetailView(LoginRequiredMixin, UserOwnsObjectMixin, DetailView):
    """Display details of a specific contact."""
    model = Contact
    template_name = 'crm_app/contact_detail.html'
    context_object_name = 'contact'

    def get_queryset(self):
        return Contact.objects.filter(owner=self.request.user).select_related('company').prefetch_related('deals', 'activities')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        contact = self.get_object()
        context['deals'] = contact.deals.all()
        context['activities'] = contact.activities.all()[:10]
        return context


class ContactCreateView(LoginRequiredMixin, CreateView):
    """Create a new contact."""
    model = Contact
    template_name = 'crm_app/contact_form.html'
    form_class = ContactForm
    success_url = reverse_lazy('contact-list')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


class ContactUpdateView(LoginRequiredMixin, UserOwnsObjectMixin, UpdateView):
    """Update an existing contact."""
    model = Contact
    template_name = 'crm_app/contact_form.html'
    form_class = ContactForm
    success_url = reverse_lazy('contact-list')

    def get_queryset(self):
        return Contact.objects.filter(owner=self.request.user)


class ContactDeleteView(LoginRequiredMixin, UserOwnsObjectMixin, DeleteView):
    """Delete a contact."""
    model = Contact
    template_name = 'crm_app/contact_confirm_delete.html'
    success_url = reverse_lazy('contact-list')

    def get_queryset(self):
        return Contact.objects.filter(owner=self.request.user)


# ==================== Deal Views ====================

class DealListView(LoginRequiredMixin, ListView):
    """List all deals for the logged-in user."""
    model = Deal
    template_name = 'crm_app/deal_list.html'
    context_object_name = 'deals'
    paginate_by = 20

    def get_queryset(self):
        queryset = Deal.objects.filter(owner=self.request.user).select_related('company', 'contact')
        
        # Filter by stage
        stage_filter = self.request.GET.get('stage')
        if stage_filter:
            queryset = queryset.filter(stage=stage_filter)
        
        # Filter by status
        status_filter = self.request.GET.get('status')
        if status_filter:
            queryset = queryset.filter(status=status_filter)
        
        # Search
        search = self.request.GET.get('search')
        if search:
            queryset = queryset.filter(
                Q(title__icontains=search) |
                Q(company__name__icontains=search)
            )
        
        return queryset.order_by('-expected_close_date')


class DealDetailView(LoginRequiredMixin, UserOwnsObjectMixin, DetailView):
    """Display details of a specific deal."""
    model = Deal
    template_name = 'crm_app/deal_detail.html'
    context_object_name = 'deal'

    def get_queryset(self):
        return Deal.objects.filter(owner=self.request.user).select_related(
            'company', 'contact'
        ).prefetch_related('activities')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        deal = self.get_object()
        context['activities'] = deal.activities.all()
        return context


class DealCreateView(LoginRequiredMixin, CreateView):
    """Create a new deal."""
    model = Deal
    template_name = 'crm_app/deal_form.html'
    form_class = DealForm
    success_url = reverse_lazy('deal-list')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


class DealUpdateView(LoginRequiredMixin, UserOwnsObjectMixin, UpdateView):
    """Update an existing deal."""
    model = Deal
    template_name = 'crm_app/deal_form.html'
    form_class = DealForm
    success_url = reverse_lazy('deal-list')

    def get_queryset(self):
        return Deal.objects.filter(owner=self.request.user)


class DealDeleteView(LoginRequiredMixin, DeleteView):
    """Delete a deal."""
    model = Deal
    template_name = 'crm_app/deal_confirm_delete.html'
    success_url = reverse_lazy('deal-list')

    def get_queryset(self):
        return Deal.objects.filter(owner=self.request.user)


# ==================== REST API Views ====================

class CompanyViewSet(viewsets.ModelViewSet):
    """API ViewSet for Company model."""
    serializer_class = CompanySerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        if getattr(self, "swagger_fake_view", False):
            return Company.objects.none()
        return Company.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class ContactViewSet(viewsets.ModelViewSet):
    """API ViewSet for Contact model."""
    serializer_class = ContactSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        if getattr(self, "swagger_fake_view", False):
            return Contact.objects.none()
        return Contact.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class DealViewSet(viewsets.ModelViewSet):
    """API ViewSet for Deal model."""
    serializer_class = DealSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        if getattr(self, "swagger_fake_view", False):
            return Deal.objects.none()
        return Deal.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class ActivityViewSet(viewsets.ModelViewSet):
    """API ViewSet for Activity model."""
    serializer_class = ActivitySerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        if getattr(self, "swagger_fake_view", False):
            return Activity.objects.none()
        return Activity.objects.filter(
            Q(assigned_to=self.request.user) |
            Q(contact__owner=self.request.user)
        )


class TaskViewSet(viewsets.ModelViewSet):
    """API ViewSet for Task model."""
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        if getattr(self, "swagger_fake_view", False):
            return Task.objects.none()
        return Task.objects.filter(assigned_to=self.request.user)


class PipelineViewSet(viewsets.ModelViewSet):
    """API ViewSet for Pipeline model."""
    serializer_class = PipelineSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        if getattr(self, "swagger_fake_view", False):
            return Pipeline.objects.none()
        return Pipeline.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


# ==================== Export Views ====================

@login_required
def export_companies(request):
    """Export companies to CSV or PDF format."""
    from .export_utils import export_companies_to_csv, export_companies_to_pdf, HAS_REPORTLAB
    
    companies = Company.objects.filter(owner=request.user).order_by('-updated_at')
    export_format = request.GET.get('format', 'csv')
    
    logger.info(f"Exporting {companies.count()} companies to {export_format} by user {request.user.username}")
    
    if export_format == 'pdf':
        if not HAS_REPORTLAB:
            logger.warning("PDF export requested but reportlab not installed, falling back to CSV")
            return export_companies_to_csv(companies)
        return export_companies_to_pdf(companies)
    else:
        return export_companies_to_csv(companies)


@login_required
def export_contacts(request):
    """Export contacts to CSV format."""
    from .export_utils import export_contacts_to_csv
    
    contacts = Contact.objects.filter(owner=request.user).select_related('company').order_by('-updated_at')
    
    logger.info(f"Exporting {contacts.count()} contacts to CSV by user {request.user.username}")
    
    return export_contacts_to_csv(contacts)


@login_required
def export_deals(request):
    """Export deals to CSV or PDF format."""
    from .export_utils import export_deals_to_csv, export_deals_to_pdf, HAS_REPORTLAB
    
    deals = Deal.objects.filter(owner=request.user).select_related('company', 'contact').order_by('-updated_at')
    export_format = request.GET.get('format', 'csv')
    
    logger.info(f"Exporting {deals.count()} deals to {export_format} by user {request.user.username}")
    
    if export_format == 'pdf':
        if not HAS_REPORTLAB:
            logger.warning("PDF export requested but reportlab not installed, falling back to CSV")
            return export_deals_to_csv(deals)
        return export_deals_to_pdf(deals)
    else:
        return export_deals_to_csv(deals)


# ==================== Error Handlers ====================

def error_404(request, exception=None):
    """Handle 404 Page Not Found errors."""
    logger.warning(
        f"404 Page Not Found: {request.path}",
        extra={
            'user': str(request.user) if request.user.is_authenticated else 'Anonymous',
            'method': request.method,
            'path': request.path,
        }
    )
    return render(request, 'crm_app/404.html', status=404)


def error_403(request, exception=None):
    """Handle 403 Forbidden/Permission Denied errors."""
    logger.warning(
        f"403 Permission Denied: {request.path}",
        extra={
            'user': str(request.user) if request.user.is_authenticated else 'Anonymous',
            'method': request.method,
            'path': request.path,
        }
    )
    return render(request, 'crm_app/403.html', status=403)


def error_500(request):
    """Handle 500 Server errors."""
    logger.error(
        f"500 Server Error: {request.path}",
        extra={
            'user': str(request.user) if request.user.is_authenticated else 'Anonymous',
            'method': request.method,
            'path': request.path,
        }
    )
    return render(request, 'crm_app/500.html', status=500)
