import pytest
from datetime import datetime, timedelta
from django.contrib.auth.models import User
from crm_app.models import Company, Contact, Deal, Pipeline, Task, Activity


@pytest.fixture
def test_user(db):
    """Create a test user."""
    return User.objects.create_user(
        username='testuser',
        email='test@example.com',
        password='testpass123'
    )


@pytest.fixture
def test_company(db, test_user):
    """Create a test company."""
    return Company.objects.create(
        name='Test Company',
        industry='Technology',
        owner=test_user,
        annual_revenue=1000000,
        employee_count=50,
        status='prospect'
    )


@pytest.fixture
def test_contact(db, test_user, test_company):
    """Create a test contact."""
    return Contact.objects.create(
        first_name='John',
        last_name='Doe',
        email='john@example.com',
        phone='+1234567890',
        company=test_company,
        owner=test_user,
        job_title='Manager'
    )


@pytest.fixture
def test_pipeline(db, test_user):
    """Create a test pipeline."""
    return Pipeline.objects.create(
        name='Sales Pipeline',
        description='Standard sales process',
        owner=test_user
    )


@pytest.fixture
def test_deal(db, test_user, test_company, test_pipeline):
    """Create a test deal."""
    return Deal.objects.create(
        title='Enterprise Package',
        company=test_company,
        owner=test_user,
        amount=50000,
        probability=75,
        status='proposal',
        stage='proposal',
        expected_close_date=datetime.now().date() + timedelta(days=30)
    )


@pytest.fixture
def test_task(db, test_user):
    """Create a test task."""
    return Task.objects.create(
        title='Follow up with client',
        description='Send proposal email',
        assigned_to=test_user,
        created_by=test_user,
        priority='high',
        due_date=datetime.now() + timedelta(days=3)
    )


@pytest.fixture
def test_activity(db, test_user, test_contact):
    """Create a test activity."""
    return Activity.objects.create(
        activity_type='call',
        subject='Initial discovery call',
        description='Initial discovery call with client',
        contact=test_contact,
        assigned_to=test_user,
        completed=False
    )
