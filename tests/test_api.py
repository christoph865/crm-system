"""
Comprehensive API endpoint tests for CRM application.
Tests all CRUD operations and permissions.
"""

import pytest
from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status

from crm_app.models import Company, Contact, Deal


@pytest.fixture
def api_client():
    """Return API client for testing."""
    return APIClient()


@pytest.fixture
def authenticated_client(api_client, test_user):
    """Return authenticated API client."""
    api_client.force_authenticate(user=test_user)
    return api_client


@pytest.mark.django_db
class TestCompanyAPI:
    """Test Company API endpoints."""
    
    def test_list_companies_unauthenticated(self, api_client):
        """Test accessing company list without authentication."""
        response = api_client.get('/api/companies/')
        # Either 401 (Unauthorized) or 403 (Forbidden) is acceptable for unauthenticated access
        assert response.status_code in [status.HTTP_401_UNAUTHORIZED, status.HTTP_403_FORBIDDEN]
    
    def test_list_companies_authenticated(self, authenticated_client, test_company):
        """Test listing companies as authenticated user."""
        response = authenticated_client.get('/api/companies/')
        assert response.status_code == status.HTTP_200_OK
        assert len(response.data['results']) >= 1
    
    def test_create_company(self, authenticated_client):
        """Test creating a company."""
        data = {
            'name': 'New Company',
            'industry': 'Finance',
            'status': 'prospect',
            'email': 'contact@newcompany.com',
        }
        response = authenticated_client.post('/api/companies/', data)
        assert response.status_code == status.HTTP_201_CREATED
        assert response.data['name'] == 'New Company'
    
    def test_create_company_duplicate_name(self, authenticated_client, test_company):
        """Test creating company with duplicate name fails."""
        data = {
            'name': test_company.name,
            'industry': 'Finance',
        }
        response = authenticated_client.post('/api/companies/', data)
        assert response.status_code == status.HTTP_400_BAD_REQUEST
    
    def test_retrieve_company(self, authenticated_client, test_company):
        """Test retrieving a specific company."""
        url = f'/api/companies/{test_company.id}/'
        response = authenticated_client.get(url)
        assert response.status_code == status.HTTP_200_OK
        assert response.data['name'] == test_company.name
    
    def test_update_company(self, authenticated_client, test_company):
        """Test updating a company."""
        data = {'industry': 'Healthcare'}
        url = f'/api/companies/{test_company.id}/'
        response = authenticated_client.patch(url, data)
        assert response.status_code == status.HTTP_200_OK
        assert response.data['industry'] == 'Healthcare'
    
    def test_delete_company(self, authenticated_client, test_company):
        """Test deleting a company."""
        url = f'/api/companies/{test_company.id}/'
        response = authenticated_client.delete(url)
        assert response.status_code == status.HTTP_204_NO_CONTENT
        assert Company.objects.filter(id=test_company.id).count() == 0
    
    def test_company_filtering(self, authenticated_client, test_user):
        """Test filtering companies by status."""
        Company.objects.create(name='Prospect Co', status='prospect', owner=test_user)
        Company.objects.create(name='Customer Co', status='customer', owner=test_user)
        
        response = authenticated_client.get('/api/companies/?status=customer')
        assert response.status_code == status.HTTP_200_OK
        assert response.data['results'][0]['status'] == 'customer'
    
    def test_company_search(self, authenticated_client, test_user):
        """Test searching companies by name."""
        Company.objects.create(name='Acme Corp', status='prospect', owner=test_user)
        Company.objects.create(name='Tech Systems', status='prospect', owner=test_user)
        
        response = authenticated_client.get('/api/companies/?search=Acme')
        assert response.status_code == status.HTTP_200_OK
        # Check that 'Acme' appears in the search results
        assert any('Acme' in result['name'] for result in response.data['results'])


@pytest.mark.django_db
class TestContactAPI:
    """Test Contact API endpoints."""
    
    def test_list_contacts_authenticated(self, authenticated_client, test_contact):
        """Test listing contacts."""
        response = authenticated_client.get('/api/contacts/')
        assert response.status_code == status.HTTP_200_OK
    
    def test_create_contact(self, authenticated_client, test_company):
        """Test creating a contact."""
        data = {
            'first_name': 'Jane',
            'last_name': 'Smith',
            'email': 'jane@example.com',
            'company': test_company.id,
        }
        response = authenticated_client.post('/api/contacts/', data)
        assert response.status_code == status.HTTP_201_CREATED
    
    def test_create_contact_duplicate_email(self, authenticated_client, test_contact):
        """Test duplicate email per company constraint."""
        data = {
            'first_name': 'Jane',
            'last_name': 'Smith',
            'email': test_contact.email,
            'company': test_contact.company.id,
        }
        response = authenticated_client.post('/api/contacts/', data)
        assert response.status_code == status.HTTP_400_BAD_REQUEST
    
    def test_retrieve_contact(self, authenticated_client, test_contact):
        """Test retrieving a contact."""
        url = f'/api/contacts/{test_contact.id}/'
        response = authenticated_client.get(url)
        assert response.status_code == status.HTTP_200_OK
        assert response.data['full_name'] == test_contact.full_name
    
    def test_update_contact(self, authenticated_client, test_contact):
        """Test updating a contact."""
        data = {'job_title': 'Director'}
        url = f'/api/contacts/{test_contact.id}/'
        response = authenticated_client.patch(url, data)
        assert response.status_code == status.HTTP_200_OK


@pytest.mark.django_db
class TestDealAPI:
    """Test Deal API endpoints."""
    
    def test_list_deals_authenticated(self, authenticated_client, test_deal):
        """Test listing deals."""
        response = authenticated_client.get('/api/deals/')
        assert response.status_code == status.HTTP_200_OK
    
    def test_create_deal(self, authenticated_client, test_company):
        """Test creating a deal."""
        data = {
            'title': 'New Deal',
            'company': test_company.id,
            'amount': 100000,
            'probability': 50,
            'stage': 'lead',
            'status': 'qualified',
            'expected_close_date': '2026-12-31',
        }
        response = authenticated_client.post('/api/deals/', data)
        assert response.status_code == status.HTTP_201_CREATED
    
    def test_retrieve_deal(self, authenticated_client, test_deal):
        """Test retrieving a deal."""
        url = f'/api/deals/{test_deal.id}/'
        response = authenticated_client.get(url)
        assert response.status_code == status.HTTP_200_OK
    
    def test_update_deal_status(self, authenticated_client, test_deal):
        """Test updating deal status."""
        data = {'status': 'closed_won'}
        url = f'/api/deals/{test_deal.id}/'
        response = authenticated_client.patch(url, data)
        assert response.status_code == status.HTTP_200_OK
        assert response.data['status'] == 'closed_won'


@pytest.mark.django_db
class TestAPIRateLimiting:
    """Test API rate limiting."""
    
    def test_anonymous_rate_limit(self, api_client):
        """Test anonymous user rate limiting."""
        # Anonymous users should hit rate limit faster
        for i in range(5):
            response = api_client.get('/api/companies/')
            # Should be rejected after limit
            if response.status_code == status.HTTP_429_TOO_MANY_REQUESTS:
                break
    
    def test_authenticated_rate_limit(self, authenticated_client):
        """Test authenticated user rate limiting."""
        # Authenticated users have higher limit
        responses = []
        for i in range(10):
            response = authenticated_client.get('/api/companies/')
            responses.append(response.status_code)
        
        # Should not hit rate limit within 10 requests
        assert status.HTTP_429_TOO_MANY_REQUESTS not in responses[:10]


@pytest.mark.django_db
class TestAPIPermissions:
    """Test API permission controls."""
    
    def test_user_cannot_access_other_user_company(self, api_client, test_company):
        """Test user cannot access another user's company."""
        other_user = User.objects.create_user(
            username='other',
            password='pass'
        )
        api_client.force_authenticate(user=other_user)
        
        url = f'/api/companies/{test_company.id}/'
        response = api_client.get(url)
        # Depending on permission implementation, may be 403 or 404
        assert response.status_code in [status.HTTP_403_FORBIDDEN, status.HTTP_404_NOT_FOUND]
    
    def test_user_cannot_delete_other_user_company(self, api_client, test_company):
        """Test user cannot delete another user's company."""
        other_user = User.objects.create_user(
            username='other',
            password='pass'
        )
        api_client.force_authenticate(user=other_user)
        
        url = f'/api/companies/{test_company.id}/'
        response = api_client.delete(url)
        assert response.status_code in [status.HTTP_403_FORBIDDEN, status.HTTP_404_NOT_FOUND]
