import pytest
from django.urls import reverse
from django.test import Client
from crm_app.models import Company


@pytest.mark.django_db
class TestAuthViews:
    """Test authentication views."""
    
    def test_login_page_accessible(self, client):
        """Test login page is accessible."""
        response = client.get(reverse('login'))
        assert response.status_code == 200
        assert 'CRM System Login' in response.content.decode()
    
    def test_login_with_valid_credentials(self, client, test_user):
        """Test login with valid credentials."""
        response = client.post(
            reverse('login'),
            {'username': 'testuser', 'password': 'testpass123'}
        )
        assert response.status_code == 302
        assert response.url == reverse('dashboard')
    
    def test_login_with_invalid_credentials(self, client):
        """Test login with invalid credentials."""
        response = client.post(
            reverse('login'),
            {'username': 'testuser', 'password': 'wrongpassword'}
        )
        assert response.status_code == 200
        assert 'Invalid credentials' in response.content.decode() or \
               'Login' in response.content.decode()


@pytest.mark.django_db
class TestDashboardView:
    """Test dashboard view."""
    
    def test_dashboard_requires_login(self, client):
        """Test dashboard requires authentication."""
        response = client.get(reverse('dashboard'))
        assert response.status_code == 302
        assert 'login' in response.url
    
    def test_dashboard_accessible_for_authenticated_user(self, client, test_user):
        """Test dashboard is accessible for logged-in users."""
        client.login(username='testuser', password='testpass123')
        response = client.get(reverse('dashboard'))
        assert response.status_code == 200
        assert 'Dashboard' in response.content.decode() or \
               'dashboard' in response.content.decode().lower()


@pytest.mark.django_db
class TestCompanyViews:
    """Test company views."""
    
    def test_company_list_requires_login(self, client):
        """Test company list requires authentication."""
        response = client.get(reverse('company-list'))
        assert response.status_code == 302
    
    def test_company_list_accessible_for_authenticated_user(
        self, client, test_user, test_company
    ):
        """Test company list is accessible for logged-in users."""
        client.login(username='testuser', password='testpass123')
        response = client.get(reverse('company-list'))
        assert response.status_code == 200
        assert 'Test Company' in response.content.decode()
    
    def test_company_detail_view(self, client, test_user, test_company):
        """Test company detail view."""
        client.login(username='testuser', password='testpass123')
        response = client.get(
            reverse('company-detail', kwargs={'pk': test_company.id})
        )
        assert response.status_code == 200
        assert 'Test Company' in response.content.decode()
    
    def test_company_create_view(self, client, test_user):
        """Test company create view."""
        client.login(username='testuser', password='testpass123')
        response = client.get(reverse('company-create'))
        assert response.status_code == 200


@pytest.mark.django_db
class TestContactViews:
    """Test contact views."""
    
    def test_contact_list_requires_login(self, client):
        """Test contact list requires authentication."""
        response = client.get(reverse('contact-list'))
        assert response.status_code == 302
    
    def test_contact_list_accessible_for_authenticated_user(
        self, client, test_user, test_contact
    ):
        """Test contact list is accessible for logged-in users."""
        client.login(username='testuser', password='testpass123')
        response = client.get(reverse('contact-list'))
        assert response.status_code == 200
        assert 'John' in response.content.decode() or 'Doe' in response.content.decode()


@pytest.mark.django_db
class TestDealViews:
    """Test deal views."""
    
    def test_deal_list_requires_login(self, client):
        """Test deal list requires authentication."""
        response = client.get(reverse('deal-list'))
        assert response.status_code == 302
    
    def test_deal_list_accessible_for_authenticated_user(
        self, client, test_user, test_deal
    ):
        """Test deal list is accessible for logged-in users."""
        client.login(username='testuser', password='testpass123')
        response = client.get(reverse('deal-list'))
        assert response.status_code == 200
        assert 'Enterprise Package' in response.content.decode()
