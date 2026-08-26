"""
URL configuration for CRM app.
"""

from django.urls import path, include
from django.contrib.auth.views import LoginView, LogoutView
from rest_framework.routers import DefaultRouter
from . import views

# REST Framework Router
router = DefaultRouter()
router.register(r'companies', views.CompanyViewSet, basename='company-api')
router.register(r'contacts', views.ContactViewSet, basename='contact-api')
router.register(r'deals', views.DealViewSet, basename='deal-api')
router.register(r'activities', views.ActivityViewSet, basename='activity-api')
router.register(r'tasks', views.TaskViewSet, basename='task-api')
router.register(r'pipelines', views.PipelineViewSet, basename='pipeline-api')

# Web Views URLs
urlpatterns = [
    # Authentication
    path('accounts/login/', LoginView.as_view(template_name='crm_app/login.html', next_page='dashboard'), name='login'),
    path('accounts/logout/', LogoutView.as_view(next_page='login'), name='logout'),
    
    # Dashboard
    path('', views.dashboard, name='dashboard'),
    
    # Companies
    path('companies/', views.CompanyListView.as_view(), name='company-list'),
    path('companies/add/', views.CompanyCreateView.as_view(), name='company-create'),
    path('companies/<int:pk>/', views.CompanyDetailView.as_view(), name='company-detail'),
    path('companies/<int:pk>/edit/', views.CompanyUpdateView.as_view(), name='company-update'),
    path('companies/<int:pk>/delete/', views.CompanyDeleteView.as_view(), name='company-delete'),
    
    # Contacts
    path('contacts/', views.ContactListView.as_view(), name='contact-list'),
    path('contacts/add/', views.ContactCreateView.as_view(), name='contact-create'),
    path('contacts/<int:pk>/', views.ContactDetailView.as_view(), name='contact-detail'),
    path('contacts/<int:pk>/edit/', views.ContactUpdateView.as_view(), name='contact-update'),
    path('contacts/<int:pk>/delete/', views.ContactDeleteView.as_view(), name='contact-delete'),
    
    # Deals
    path('deals/', views.DealListView.as_view(), name='deal-list'),
    path('deals/add/', views.DealCreateView.as_view(), name='deal-create'),
    path('deals/<int:pk>/', views.DealDetailView.as_view(), name='deal-detail'),
    path('deals/<int:pk>/edit/', views.DealUpdateView.as_view(), name='deal-update'),
    path('deals/<int:pk>/delete/', views.DealDeleteView.as_view(), name='deal-delete'),
    
    # Export URLs
    path('export/companies/', views.export_companies, name='export-companies'),
    path('export/contacts/', views.export_contacts, name='export-contacts'),
    path('export/deals/', views.export_deals, name='export-deals'),
    
    # API URLs
    path('api/', include(router.urls)),
]
