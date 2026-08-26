"""
Management command to populate the database with test data.
Creates 5 companies, 5 contacts, and 20 deals with various statuses and stages.
"""

from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta
from crm_app.models import Company, Contact, Deal, Activity
import random


class Command(BaseCommand):
    help = 'Populate database with test data for graphics and testing'

    def add_arguments(self, parser):
        parser.add_argument(
            '--user',
            type=str,
            default='admin',
            help='Username to assign as owner for test data'
        )

    def handle(self, *args, **options):
        username = options['user']
        
        try:
            owner = User.objects.get(username=username)
        except User.DoesNotExist:
            self.stdout.write(
                self.style.ERROR(f'User "{username}" does not exist. Create a user first.')
            )
            return

        # Clear existing test data if needed
        if input('Clear existing data? (y/n): ').lower() == 'y':
            Company.objects.filter(owner=owner).delete()
            Contact.objects.filter(owner=owner).delete()
            Deal.objects.filter(owner=owner).delete()

        # Create companies
        company_data = [
            {
                'name': 'TechCorp Industries',
                'industry': 'Technology',
                'status': 'customer',
                'website': 'https://techcorp.example.com',
                'email': 'contact@techcorp.com',
                'phone': '+1 (555) 123-4567',
                'annual_revenue': 5000000,
                'employee_count': 150
            },
            {
                'name': 'Global Finance Solutions',
                'industry': 'Finance',
                'status': 'customer',
                'website': 'https://globalfinance.example.com',
                'email': 'hello@globalfinance.com',
                'phone': '+1 (555) 234-5678',
                'annual_revenue': 12000000,
                'employee_count': 300
            },
            {
                'name': 'Creative Design Studios',
                'industry': 'Design',
                'status': 'prospect',
                'website': 'https://creativedesign.example.com',
                'email': 'info@creativedesign.com',
                'phone': '+1 (555) 345-6789',
                'annual_revenue': 2000000,
                'employee_count': 50
            },
            {
                'name': 'CloudBase Infrastructure',
                'industry': 'Technology',
                'status': 'prospect',
                'website': 'https://cloudbase.example.com',
                'email': 'sales@cloudbase.com',
                'phone': '+1 (555) 456-7890',
                'annual_revenue': 8000000,
                'employee_count': 200
            },
            {
                'name': 'Retail Ventures Inc',
                'industry': 'Retail',
                'status': 'inactive',
                'website': 'https://retailventures.example.com',
                'email': 'contact@retailventures.com',
                'phone': '+1 (555) 567-8901',
                'annual_revenue': 3000000,
                'employee_count': 75
            }
        ]

        companies = []
        for data in company_data:
            company, created = Company.objects.get_or_create(
                name=data['name'],
                owner=owner,
                defaults=data
            )
            companies.append(company)
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ Created company: {company.name}'))
            else:
                self.stdout.write(f'  Company already exists: {company.name}')

        # Create contacts
        contact_data = [
            {
                'first_name': 'John',
                'last_name': 'Anderson',
                'title': 'CEO',
                'job_title': 'Chief Executive Officer',
                'company': companies[0],
                'email': 'john@techcorp.com',
                'phone': '+1 (555) 111-1111'
            },
            {
                'first_name': 'Sarah',
                'last_name': 'Martinez',
                'title': 'Director',
                'job_title': 'Sales Director',
                'company': companies[1],
                'email': 'sarah@globalfinance.com',
                'phone': '+1 (555) 222-2222'
            },
            {
                'first_name': 'Michael',
                'last_name': 'Thompson',
                'title': 'Manager',
                'job_title': 'Project Manager',
                'company': companies[2],
                'email': 'michael@creativedesign.com',
                'phone': '+1 (555) 333-3333'
            },
            {
                'first_name': 'Emily',
                'last_name': 'Chen',
                'title': 'Manager',
                'job_title': 'Product Manager',
                'company': companies[3],
                'email': 'emily@cloudbase.com',
                'phone': '+1 (555) 444-4444'
            },
            {
                'first_name': 'David',
                'last_name': 'Wilson',
                'title': 'Coordinator',
                'job_title': 'Business Development Coordinator',
                'company': companies[4],
                'email': 'david@retailventures.com',
                'phone': '+1 (555) 555-5555'
            }
        ]

        contacts = []
        for data in contact_data:
            contact, created = Contact.objects.get_or_create(
                email=data['email'],
                owner=owner,
                defaults=data
            )
            contacts.append(contact)
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ Created contact: {contact.full_name}'))
            else:
                self.stdout.write(f'  Contact already exists: {contact.full_name}')

        # Create deals with various statuses and stages
        deal_templates = [
            # Lead stage deals
            {'title': 'Initial Consultation Package', 'company': companies[2], 'contact': contacts[2], 'amount': 15000, 'stage': 'lead', 'status': 'qualified', 'probability': 20},
            {'title': 'Enterprise Platform Migration', 'company': companies[3], 'contact': contacts[3], 'amount': 250000, 'stage': 'lead', 'status': 'qualified', 'probability': 15},
            
            # Opportunity stage deals
            {'title': 'Cloud Infrastructure Upgrade', 'company': companies[0], 'contact': contacts[0], 'amount': 85000, 'stage': 'opportunity', 'status': 'qualified', 'probability': 35},
            {'title': 'Financial Analytics System', 'company': companies[1], 'contact': contacts[1], 'amount': 120000, 'stage': 'opportunity', 'status': 'qualified', 'probability': 40},
            {'title': 'Design Studio Branding Refresh', 'company': companies[2], 'contact': contacts[2], 'amount': 35000, 'stage': 'opportunity', 'status': 'qualified', 'probability': 50},
            
            # Proposal stage deals
            {'title': 'Multi-Year Support Contract', 'company': companies[0], 'contact': contacts[0], 'amount': 45000, 'stage': 'proposal', 'status': 'proposal', 'probability': 60},
            {'title': 'Data Integration Platform', 'company': companies[1], 'contact': contacts[1], 'amount': 95000, 'stage': 'proposal', 'status': 'proposal', 'probability': 65},
            {'title': 'API Development Services', 'company': companies[3], 'contact': contacts[3], 'amount': 55000, 'stage': 'proposal', 'status': 'proposal', 'probability': 70},
            
            # Negotiation stage deals
            {'title': 'Enterprise License Agreement', 'company': companies[1], 'contact': contacts[1], 'amount': 180000, 'stage': 'negotiation', 'status': 'negotiation', 'probability': 75},
            {'title': 'Infrastructure as a Service Contract', 'company': companies[3], 'contact': contacts[3], 'amount': 150000, 'stage': 'negotiation', 'status': 'negotiation', 'probability': 80},
            {'title': 'Managed Services Agreement', 'company': companies[0], 'contact': contacts[0], 'amount': 72000, 'stage': 'negotiation', 'status': 'negotiation', 'probability': 85},
            
            # Closed Won deals
            {'title': 'Security Audit Implementation', 'company': companies[0], 'contact': contacts[0], 'amount': 48000, 'stage': 'closed', 'status': 'closed_won', 'probability': 100},
            {'title': 'Compliance Framework Setup', 'company': companies[1], 'contact': contacts[1], 'amount': 68000, 'stage': 'closed', 'status': 'closed_won', 'probability': 100},
            {'title': 'Digital Transformation Initiative', 'company': companies[1], 'contact': contacts[1], 'amount': 195000, 'stage': 'closed', 'status': 'closed_won', 'probability': 100},
            
            # Closed Lost deals
            {'title': 'Budget Optimization Program', 'company': companies[2], 'contact': contacts[2], 'amount': 32000, 'stage': 'closed', 'status': 'closed_lost', 'probability': 0},
            {'title': 'Retail POS System Integration', 'company': companies[4], 'contact': contacts[4], 'amount': 42000, 'stage': 'closed', 'status': 'closed_lost', 'probability': 0},
            
            # Additional mixed deals for better distribution
            {'title': 'Advanced Analytics Dashboard', 'company': companies[2], 'contact': contacts[2], 'amount': 28000, 'stage': 'proposal', 'status': 'proposal', 'probability': 55},
            {'title': 'Cybersecurity Consultation', 'company': companies[3], 'contact': contacts[3], 'amount': 65000, 'stage': 'opportunity', 'status': 'qualified', 'probability': 45},
            {'title': 'Performance Optimization', 'company': companies[0], 'contact': contacts[0], 'amount': 38000, 'stage': 'negotiation', 'status': 'negotiation', 'probability': 82},
            {'title': 'Training & Enablement Program', 'company': companies[1], 'contact': contacts[1], 'amount': 55000, 'stage': 'lead', 'status': 'qualified', 'probability': 25},
        ]

        deals = []
        now = timezone.now()
        
        for idx, template in enumerate(deal_templates):
            # Vary the expected close date
            days_offset = random.randint(7, 180)
            expected_close = now + timedelta(days=days_offset)
            
            # If deal is closed, set actual close date
            actual_close = None
            if template['status'] in ['closed_won', 'closed_lost']:
                actual_close = expected_close - timedelta(days=random.randint(1, 30))
            
            deal, created = Deal.objects.get_or_create(
                title=template['title'],
                company=template['company'],
                owner=owner,
                defaults={
                    'contact': template['contact'],
                    'amount': template['amount'],
                    'currency': random.choice(['USD', 'EUR', 'GBP']),
                    'stage': template['stage'],
                    'status': template['status'],
                    'probability': template['probability'],
                    'expected_close_date': expected_close.date(),
                    'actual_close_date': actual_close.date() if actual_close else None,
                    'description': f'This is a test deal for {template["company"].name}. Created for testing dashboard analytics and reporting features.'
                }
            )
            deals.append(deal)
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ Created deal: {deal.title}'))
            else:
                self.stdout.write(f'  Deal already exists: {deal.title}')

        # Create some activities for the deals
        activity_types = ['call', 'email', 'meeting', 'note']
        activity_subjects = [
            'Initial contact established',
            'Product demo scheduled',
            'Quote sent to client',
            'Client feedback received',
            'Pricing negotiation',
            'Contract review',
            'Final approval pending',
            'Implementation planning',
        ]

        for deal in deals[:10]:  # Add activities to first 10 deals
            for _ in range(random.randint(1, 3)):
                Activity.objects.get_or_create(
                    deal=deal,
                    subject=random.choice(activity_subjects),
                    defaults={
                        'description': 'Test activity for dashboard visualization',
                        'activity_type': random.choice(activity_types),
                        'contact': deal.contact,
                        'company': deal.company,
                        'assigned_to': owner,
                    }
                )

        self.stdout.write(self.style.SUCCESS('\n✅ Test data population complete!'))
        self.stdout.write(self.style.SUCCESS(f'Created {len(companies)} companies, {len(contacts)} contacts, and {len(deals)} deals'))
        self.stdout.write('\nNow you can:')
        self.stdout.write('1. Log in with your admin account')
        self.stdout.write('2. Navigate to the dashboard to see the charts')
        self.stdout.write('3. View companies, contacts, and deals lists with test data')
        self.stdout.write('4. Test filters, search, and export features')
