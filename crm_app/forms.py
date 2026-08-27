"""
Custom forms for the CRM application with validation and error handling.
"""

from django import forms
from django.core.validators import URLValidator, EmailValidator
from django.core.exceptions import ValidationError
from django.utils import timezone
from .models import Company, Contact, Deal, Task, Activity, Pipeline


class CompanyForm(forms.ModelForm):
    """Form for creating and updating companies."""
    
    class Meta:
        model = Company
        fields = ['name', 'industry', 'status', 'website', 'phone', 'email', 
                  'address', 'city', 'state', 'country', 'postal_code', 
                  'annual_revenue', 'employee_count']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter company name',
                'required': True
            }),
            'industry': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., Technology, Finance'
            }),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'website': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'https://example.com'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '+1 (555) 123-4567'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'contact@example.com'
            }),
            'address': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Street address'
            }),
            'city': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'City'
            }),
            'state': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'State/Province'
            }),
            'country': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Country'
            }),
            'postal_code': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Postal code'
            }),
            'annual_revenue': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0.00'
            }),
            'employee_count': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0'
            }),
        }
    
    def clean_name(self):
        """Validate company name is not empty and unique."""
        name = self.cleaned_data.get('name')
        if not name or not name.strip():
            raise ValidationError('Company name cannot be empty.')
        if len(name) < 2:
            raise ValidationError('Company name must be at least 2 characters long.')
        if len(name) > 200:
            raise ValidationError('Company name cannot exceed 200 characters.')
        return name
    
    def clean_email(self):
        """Validate email format."""
        email = self.cleaned_data.get('email')
        if email:
            validator = EmailValidator()
            try:
                validator(email)
            except ValidationError:
                raise ValidationError('Please enter a valid email address.')
        return email
    
    def clean_website(self):
        """Validate website URL format."""
        website = self.cleaned_data.get('website')
        if website:
            validator = URLValidator()
            try:
                validator(website)
            except ValidationError:
                raise ValidationError('Please enter a valid URL (e.g., https://example.com).')
        return website
    
    def clean_annual_revenue(self):
        """Validate annual revenue is positive."""
        revenue = self.cleaned_data.get('annual_revenue')
        if revenue is not None and revenue < 0:
            raise ValidationError('Annual revenue cannot be negative.')
        return revenue
    
    def clean_employee_count(self):
        """Validate employee count is positive."""
        count = self.cleaned_data.get('employee_count')
        if count is not None and count < 0:
            raise ValidationError('Employee count cannot be negative.')
        return count


class ContactForm(forms.ModelForm):
    """Form for creating and updating contacts."""
    
    class Meta:
        model = Contact
        fields = ['first_name', 'last_name', 'title', 'job_title', 'company', 
                  'email', 'phone', 'mobile', 'address', 'city', 'state', 
                  'country', 'postal_code', 'linkedin_url', 'twitter_handle', 'notes']
        widgets = {
            'first_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'First name',
                'required': True
            }),
            'last_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Last name',
                'required': True
            }),
            'title': forms.Select(attrs={'class': 'form-select'}),
            'job_title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., CEO, Manager'
            }),
            'company': forms.Select(attrs={'class': 'form-select'}),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'contact@example.com'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '+1 (555) 123-4567'
            }),
            'mobile': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '+1 (555) 987-6543'
            }),
            'address': forms.TextInput(attrs={'class': 'form-control'}),
            'city': forms.TextInput(attrs={'class': 'form-control'}),
            'state': forms.TextInput(attrs={'class': 'form-control'}),
            'country': forms.TextInput(attrs={'class': 'form-control'}),
            'postal_code': forms.TextInput(attrs={'class': 'form-control'}),
            'linkedin_url': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'https://linkedin.com/in/...'
            }),
            'twitter_handle': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '@twitter_handle'
            }),
            'notes': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Add any notes about this contact'
            }),
        }
    
    def clean_first_name(self):
        """Validate first name."""
        name = self.cleaned_data.get('first_name')
        if not name or not name.strip():
            raise ValidationError('First name cannot be empty.')
        return name
    
    def clean_last_name(self):
        """Validate last name."""
        name = self.cleaned_data.get('last_name')
        if not name or not name.strip():
            raise ValidationError('Last name cannot be empty.')
        return name
    
    def clean_email(self):
        """Validate email format."""
        email = self.cleaned_data.get('email')
        if email:
            validator = EmailValidator()
            try:
                validator(email)
            except ValidationError:
                raise ValidationError('Please enter a valid email address.')
        return email


class DealForm(forms.ModelForm):
    """Form for creating and updating deals."""
    
    class Meta:
        model = Deal
        fields = ['title', 'company', 'contact', 'amount', 'currency', 'status', 
                  'stage', 'probability', 'expected_close_date', 'actual_close_date', 'description']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Deal name',
                'required': True
            }),
            'company': forms.Select(attrs={'class': 'form-select', 'required': True}),
            'contact': forms.Select(attrs={'class': 'form-select'}),
            'amount': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0.00',
                'required': True
            }),
            'currency': forms.Select(attrs={'class': 'form-select'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'stage': forms.Select(attrs={'class': 'form-select'}),
            'probability': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '0',
                'max': '100',
                'placeholder': '0-100'
            }),
            'expected_close_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date',
                'required': True
            }),
            'actual_close_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Deal description'
            }),
        }
    
    def clean_title(self):
        """Validate deal title."""
        title = self.cleaned_data.get('title')
        if not title or not title.strip():
            raise ValidationError('Deal title cannot be empty.')
        return title
    
    def clean_amount(self):
        """Validate deal amount."""
        amount = self.cleaned_data.get('amount')
        if amount is not None:
            if amount <= 0:
                raise ValidationError('Deal amount must be greater than 0.')
            if amount > 999999999:
                raise ValidationError('Deal amount is too large.')
        return amount
    
    def clean_probability(self):
        """Validate deal probability."""
        probability = self.cleaned_data.get('probability')
        if probability is not None:
            if probability < 0 or probability > 100:
                raise ValidationError('Probability must be between 0 and 100.')
        return probability
    
    def clean_currency(self):
        """Validate currency is selected."""
        currency = self.cleaned_data.get('currency')
        if not currency:
            raise ValidationError('Please select a currency.')
        return currency


class TaskForm(forms.ModelForm):
    """Form for creating and updating tasks."""
    
    class Meta:
        model = Task
        fields = ['title', 'description', 'priority', 'assigned_to', 'company', 
                  'contact', 'deal', 'due_date', 'completed']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Task title',
                'required': True
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Task description'
            }),
            'priority': forms.Select(attrs={'class': 'form-select'}),
            'assigned_to': forms.Select(attrs={'class': 'form-select', 'required': True}),
            'company': forms.Select(attrs={'class': 'form-select'}),
            'contact': forms.Select(attrs={'class': 'form-select'}),
            'deal': forms.Select(attrs={'class': 'form-select'}),
            'due_date': forms.DateTimeInput(attrs={
                'class': 'form-control',
                'type': 'datetime-local',
                'required': True
            }),
            'completed': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
    
    def clean_title(self):
        """Validate task title."""
        title = self.cleaned_data.get('title')
        if not title or not title.strip():
            raise ValidationError('Task title cannot be empty.')
        return title
    
    def clean_due_date(self):
        """Validate due date is in the future."""
        due_date = self.cleaned_data.get('due_date')
        if due_date and due_date < timezone.now():
            raise ValidationError('Due date must be in the future.')
        return due_date


class ActivityForm(forms.ModelForm):
    """Form for creating and updating activities."""
    
    class Meta:
        model = Activity
        fields = ['activity_type', 'subject', 'description', 'company', 
                  'contact', 'deal', 'assigned_to', 'due_date', 'completed']
        widgets = {
            'activity_type': forms.Select(attrs={'class': 'form-select', 'required': True}),
            'subject': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Activity subject',
                'required': True
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Activity details'
            }),
            'company': forms.Select(attrs={'class': 'form-select'}),
            'contact': forms.Select(attrs={'class': 'form-select'}),
            'deal': forms.Select(attrs={'class': 'form-select'}),
            'assigned_to': forms.Select(attrs={'class': 'form-select', 'required': True}),
            'due_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'completed': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
    
    def clean_subject(self):
        """Validate activity subject."""
        subject = self.cleaned_data.get('subject')
        if not subject or not subject.strip():
            raise ValidationError('Activity subject cannot be empty.')
        return subject
