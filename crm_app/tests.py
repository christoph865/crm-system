"""
Unit and integration tests for CRM application.
"""

from django.test import TestCase
from django.contrib.auth.models import User
from crm_app.models import Company, Contact, Deal, Activity, Task


class CompanyModelTestCase(TestCase):
    """Test cases for Company model."""

    def setUp(self):
        """Set up test data."""
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.company = Company.objects.create(
            name='Test Company',
            industry='Technology',
            status='prospect',
            email='test@company.com',
            owner=self.user
        )

    def test_company_creation(self):
        """Test creating a company."""
        self.assertEqual(self.company.name, 'Test Company')
        self.assertEqual(self.company.status, 'prospect')
        self.assertEqual(self.company.owner, self.user)

    def test_company_string_representation(self):
        """Test company string representation."""
        self.assertEqual(str(self.company), 'Test Company')

    def test_company_industry_blank(self):
        """Test creating company with blank industry."""
        company = Company.objects.create(
            name='Another Company',
            owner=self.user
        )
        self.assertEqual(company.industry, '')

    def test_unique_company_name(self):
        """Test unique constraint on company name."""
        with self.assertRaises(Exception):
            Company.objects.create(
                name='Test Company',  # Duplicate name
                owner=self.user
            )


class ContactModelTestCase(TestCase):
    """Test cases for Contact model."""

    def setUp(self):
        """Set up test data."""
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.company = Company.objects.create(
            name='Test Company',
            owner=self.user
        )
        self.contact = Contact.objects.create(
            first_name='John',
            last_name='Doe',
            email='john@company.com',
            company=self.company,
            owner=self.user
        )

    def test_contact_creation(self):
        """Test creating a contact."""
        self.assertEqual(self.contact.first_name, 'John')
        self.assertEqual(self.contact.last_name, 'Doe')
        self.assertEqual(self.contact.email, 'john@company.com')

    def test_contact_full_name_property(self):
        """Test full_name property."""
        self.assertEqual(self.contact.full_name, 'John Doe')

    def test_contact_string_representation(self):
        """Test contact string representation."""
        self.assertEqual(str(self.contact), 'John Doe')

    def test_contact_ordering(self):
        """Test contact ordering."""
        Contact.objects.create(
            first_name='Alice',
            last_name='Smith',
            email='alice@company.com',
            company=self.company,
            owner=self.user
        )
        contacts = Contact.objects.all()
        # Should be ordered by last_name, then first_name
        self.assertEqual(contacts[0].last_name, 'Doe')
        self.assertEqual(contacts[1].last_name, 'Smith')


class DealModelTestCase(TestCase):
    """Test cases for Deal model."""

    def setUp(self):
        """Set up test data."""
        from datetime import datetime, timedelta

        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.company = Company.objects.create(
            name='Test Company',
            owner=self.user
        )
        self.deal = Deal.objects.create(
            title='Test Deal',
            company=self.company,
            amount=50000.00,
            probability=50,
            expected_close_date=datetime.now().date() + timedelta(days=30),
            owner=self.user
        )

    def test_deal_creation(self):
        """Test creating a deal."""
        self.assertEqual(self.deal.title, 'Test Deal')
        self.assertEqual(self.deal.amount, 50000.00)
        self.assertEqual(self.deal.probability, 50)

    def test_deal_expected_revenue(self):
        """Test expected revenue calculation."""
        # With 50% probability on $50,000, expected revenue is $25,000
        expected = (50000.00 * 50) / 100
        self.assertEqual(self.deal.expected_revenue, expected)

    def test_deal_string_representation(self):
        """Test deal string representation."""
        self.assertIn('Test Deal', str(self.deal))
        self.assertIn('Test Company', str(self.deal))


class ActivityModelTestCase(TestCase):
    """Test cases for Activity model."""

    def setUp(self):
        """Set up test data."""
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.company = Company.objects.create(
            name='Test Company',
            owner=self.user
        )
        self.activity = Activity.objects.create(
            activity_type='email',
            subject='Follow up',
            description='Send follow up email',
            company=self.company,
            assigned_to=self.user
        )

    def test_activity_creation(self):
        """Test creating an activity."""
        self.assertEqual(self.activity.activity_type, 'email')
        self.assertEqual(self.activity.subject, 'Follow up')
        self.assertEqual(self.activity.completed, False)

    def test_activity_string_representation(self):
        """Test activity string representation."""
        self.assertIn('Follow up', str(self.activity))


class TaskModelTestCase(TestCase):
    """Test cases for Task model."""

    def setUp(self):
        """Set up test data."""
        from datetime import datetime, timedelta

        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.task = Task.objects.create(
            title='Call prospect',
            priority='high',
            assigned_to=self.user,
            due_date=datetime.now() + timedelta(days=1),
            created_by=self.user
        )

    def test_task_creation(self):
        """Test creating a task."""
        self.assertEqual(self.task.title, 'Call prospect')
        self.assertEqual(self.task.priority, 'high')
        self.assertEqual(self.task.completed, False)

    def test_task_ordering(self):
        """Test task ordering by due_date and priority."""
        from datetime import datetime, timedelta

        Task.objects.create(
            title='Low priority task',
            priority='low',
            assigned_to=self.user,
            due_date=datetime.now() + timedelta(days=5),
            created_by=self.user
        )
        tasks = Task.objects.all()
        # Should be ordered by due_date first, then by priority
        self.assertEqual(tasks[0].priority, 'high')
