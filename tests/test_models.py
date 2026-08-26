import pytest
from django.contrib.auth.models import User
from crm_app.models import Company, Contact, Deal, Pipeline, Task, Activity


@pytest.mark.django_db
class TestCompanyModel:
    """Test Company model."""
    
    def test_company_creation(self, test_company):
        """Test creating a company."""
        assert test_company.name == 'Test Company'
        assert test_company.industry == 'Technology'
        assert test_company.annual_revenue == 1000000
        assert test_company.employee_count == 50
    
    def test_company_owner(self, test_company, test_user):
        """Test company owner relationship."""
        assert test_company.owner == test_user
    
    def test_company_str(self, test_company):
        """Test company string representation."""
        assert str(test_company) == 'Test Company'


@pytest.mark.django_db
class TestContactModel:
    """Test Contact model."""
    
    def test_contact_creation(self, test_contact):
        """Test creating a contact."""
        assert test_contact.first_name == 'John'
        assert test_contact.last_name == 'Doe'
        assert test_contact.email == 'john@example.com'
    
    def test_contact_full_name(self, test_contact):
        """Test contact full name."""
        assert test_contact.full_name == 'John Doe'
    
    def test_contact_company_relationship(self, test_contact, test_company):
        """Test contact company relationship."""
        assert test_contact.company == test_company


@pytest.mark.django_db
class TestDealModel:
    """Test Deal model."""
    
    def test_deal_creation(self, test_deal):
        """Test creating a deal."""
        assert test_deal.title == 'Enterprise Package'
        assert test_deal.amount == 50000
        assert test_deal.probability == 75
    
    def test_deal_status(self, test_deal):
        """Test deal status."""
        assert test_deal.status == 'proposal'
        assert test_deal.stage == 'proposal'
    
    def test_deal_expected_revenue(self, test_deal):
        """Test deal expected revenue calculation."""
        expected = (50000 * 75) / 100
        assert test_deal.expected_revenue == expected


@pytest.mark.django_db
class TestTaskModel:
    """Test Task model."""
    
    def test_task_creation(self, test_task):
        """Test creating a task."""
        assert test_task.title == 'Follow up with client'
        assert test_task.priority == 'high'
    
    def test_task_not_completed(self, test_task):
        """Test task is not completed by default."""
        assert test_task.completed is False
    
    def test_task_mark_completed(self, test_task):
        """Test marking task as completed."""
        test_task.completed = True
        test_task.save()
        assert test_task.completed is True


@pytest.mark.django_db
class TestActivityModel:
    """Test Activity model."""
    
    def test_activity_creation(self, test_activity):
        """Test creating an activity."""
        assert test_activity.activity_type == 'call'
        assert test_activity.subject == 'Initial discovery call'
    
    def test_activity_contact_relationship(self, test_activity, test_contact):
        """Test activity contact relationship."""
        assert test_activity.contact == test_contact


@pytest.mark.django_db
class TestPipelineModel:
    """Test Pipeline model."""
    
    def test_pipeline_creation(self, test_pipeline):
        """Test creating a pipeline."""
        assert test_pipeline.name == 'Sales Pipeline'
        assert test_pipeline.description == 'Standard sales process'
