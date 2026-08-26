# Project Structure Documentation

## Directory Tree

```
django project/
├── crm_project/                    # Django project configuration
│   ├── __init__.py                 # Package initialization
│   ├── settings.py                 # Django settings and configuration
│   ├── urls.py                     # Main URL router
│   └── wsgi.py                     # WSGI application entry point
│
├── crm_app/                        # Main CRM application
│   ├── migrations/                 # Database migrations
│   │   └── __init__.py
│   ├── templates/                  # HTML templates
│   │   └── crm_app/
│   │       ├── base.html           # Base template with layout
│   │       ├── dashboard.html      # Dashboard with charts
│   │       ├── company_list.html   # Company listing page
│   │       ├── company_detail.html # Company details page
│   │       ├── company_form.html   # Company form (create/edit)
│   │       ├── company_confirm_delete.html
│   │       ├── contact_list.html
│   │       ├── contact_detail.html
│   │       ├── contact_form.html
│   │       ├── contact_confirm_delete.html
│   │       ├── deal_list.html
│   │       ├── deal_detail.html
│   │       ├── deal_form.html
│   │       └── deal_confirm_delete.html
│   ├── static/                     # Static files
│   │   └── crm_app/
│   │       ├── css/
│   │       │   └── style.css       # Custom CSS styles
│   │       └── js/
│   │           └── utils.js        # JavaScript utilities
│   ├── __init__.py                 # Package initialization
│   ├── admin.py                    # Django admin configuration
│   ├── apps.py                     # App configuration
│   ├── config.py                   # CRM configuration and analytics
│   ├── models.py                   # Database models
│   ├── serializers.py              # DRF serializers for API
│   ├── tests.py                    # Unit and integration tests
│   ├── urls.py                     # App-specific URL routing
│   └── views.py                    # View logic (class and function-based)
│
├── staticfiles/                    # Collected static files (production)
├── media/                          # User-uploaded media files
│
├── .env                            # Environment variables (git-ignored)
├── .env.example                    # Environment template
├── .gitignore                      # Git ignore rules
├── Dockerfile                      # Docker container definition
├── docker-compose.yml              # Docker compose for services
├── manage.py                       # Django management CLI
├── requirements.txt                # Python dependencies
├── setup.sh                        # Automated setup script
│
├── README.md                       # Main documentation
├── QUICKSTART.md                   # Quick start guide
├── DEPLOYMENT.md                   # Production deployment guide
└── PROJECT_STRUCTURE.md            # This file
```

## File Descriptions

### Core Django Configuration

#### `crm_project/settings.py`
Contains all Django settings:
- Installed apps configuration
- Database configuration
- Middleware setup
- Template configuration
- Static/media files paths
- REST Framework settings
- CORS configuration
- Logging setup

#### `crm_project/urls.py`
Main URL routing configuration:
- Admin panel routes
- App-specific routes
- Media/static file serving (development)
- API routes

#### `crm_project/wsgi.py`
WSGI application for production deployment

### CRM Application

#### `crm_app/models.py`
Database models:
- **Company**: Organization information
- **Contact**: Individual contacts at companies
- **Deal**: Sales opportunities
- **Activity**: Interactions (emails, calls, meetings)
- **Task**: To-do items and assignments
- **Pipeline**: Sales pipeline management

#### `crm_app/views.py`
Application logic:
- **Class-based Views**: CRUD operations for each model
- **Dashboard View**: Main dashboard with metrics
- **REST API ViewSets**: API endpoints for mobile/external apps

#### `crm_app/serializers.py`
Django REST Framework serializers for API:
- Company, Contact, Deal, Activity, Task, Pipeline serializers
- Nested relationships and read-only fields
- Custom property serialization

#### `crm_app/admin.py`
Django admin interface configuration:
- Model registration
- List displays and filtering
- Search fields
- Admin actions

#### `crm_app/urls.py`
Application URL routing:
- Web routes for views
- API routes with routers

#### `crm_app/models.py`
CRM-specific configuration:
- Status and stage definitions
- Activity type mappings
- Priority levels
- Analytics utilities

#### `crm_app/tests.py`
Unit tests:
- Model tests
- View tests (can be extended)
- Serializer tests (can be extended)

### Templates

#### `base.html`
Master template with:
- Navigation bar
- Sidebar menu
- Bootstrap 5 responsive layout
- CSS/JS includes
- Message display

#### Entity Templates
- `*_list.html`: List views with pagination and filtering
- `*_detail.html`: Detail view with related data
- `*_form.html`: Create/edit forms
- `*_confirm_delete.html`: Deletion confirmation

### Static Files

#### `css/style.css`
Custom CSS:
- Color variables
- Animations
- Responsive design
- Custom components

#### `js/utils.js`
JavaScript utilities:
- Currency formatting
- Date formatting
- Form validation
- Notification display
- API helpers

### Configuration Files

#### `.env`
Environment variables (local development):
```
SECRET_KEY=development-key
DEBUG=True
DB_ENGINE=...
```

#### `requirements.txt`
Python dependencies:
- Django 4.2
- Django REST Framework
- PostgreSQL/MySQL drivers
- Utility packages

#### `docker-compose.yml`
Multi-container setup:
- Django application
- PostgreSQL database
- Redis cache
- Volumes for persistence

#### `Dockerfile`
Container image definition

### Documentation

#### `README.md`
Comprehensive documentation:
- Features overview
- Installation guide
- API documentation
- Deployment instructions

#### `QUICKSTART.md`
Quick start in 5 minutes:
- Fastest setup method
- Docker setup option
- First steps guide

#### `DEPLOYMENT.md`
Production deployment guide:
- Server setup
- Database configuration
- Nginx setup
- SSL/TLS certificates
- Monitoring and logging

## Data Model Relationships

```
User (Django's built-in)
  ├── owns Companies
  ├── owns Contacts
  ├── owns Deals
  └── assigned to Tasks

Company
  ├── has many Contacts
  ├── has many Deals
  └── has many Activities

Contact
  ├── belongs to Company
  ├── has many Deals
  └── has many Activities

Deal
  ├── belongs to Company
  ├── belongs to Contact (optional)
  └── has many Activities

Activity
  ├── belongs to Company (optional)
  ├── belongs to Contact (optional)
  ├── belongs to Deal (optional)
  └── assigned to User

Task
  ├── assigned to User
  ├── created by User
  ├── belongs to Company (optional)
  ├── belongs to Contact (optional)
  └── belongs to Deal (optional)

Pipeline
  └── belongs to User
```

## Database Schema Overview

### Companies Table
- id, name, industry, status, website, phone, email
- address, city, state, country, postal_code
- annual_revenue, employee_count, description
- owner_id, created_at, updated_at

### Contacts Table
- id, first_name, last_name, title, job_title
- company_id, email, phone, mobile
- address, city, state, country, postal_code
- linkedin_url, twitter_handle, notes
- owner_id, created_at, updated_at

### Deals Table
- id, title, company_id, contact_id
- amount, currency, status, stage
- probability, expected_close_date, actual_close_date
- description, owner_id, created_at, updated_at

### Activities Table
- id, activity_type, subject, description
- company_id, contact_id, deal_id
- assigned_to_id, due_date, completed, completed_at
- created_at, updated_at

### Tasks Table
- id, title, description, priority
- assigned_to_id, created_by_id
- company_id, contact_id, deal_id
- due_date, completed, completed_at
- created_at, updated_at

### Pipelines Table
- id, name, description
- owner_id, created_at, updated_at

## API Endpoints Structure

```
/api/
├── companies/
│   ├── GET (list)
│   ├── POST (create)
│   └── /{id}/
│       ├── GET (detail)
│       ├── PUT (update)
│       └── DELETE (delete)
├── contacts/
├── deals/
├── activities/
├── tasks/
└── pipelines/
```

## Development Workflow

1. **Create models** in `models.py`
2. **Create serializers** in `serializers.py`
3. **Create views** in `views.py`
4. **Create templates** in `templates/`
5. **Add URLs** in `urls.py`
6. **Register in admin** in `admin.py`
7. **Write tests** in `tests.py`
8. **Create migrations**: `python manage.py makemigrations`
9. **Apply migrations**: `python manage.py migrate`

## File Size Guidelines

- Keep models focused (< 500 lines)
- Keep views organized (< 1000 lines total)
- Keep templates simple and readable
- Use template includes for reusable components
- Extract business logic to `config.py`

## Best Practices

1. **Models**: Use descriptive field names, add docstrings
2. **Views**: Use class-based views for CRUD, keep logic simple
3. **Templates**: Use template inheritance, avoid duplicate code
4. **APIs**: Use consistent naming, proper HTTP status codes
5. **Tests**: Test models, views, serializers separately
6. **Static Files**: Minimize CSS/JS, use CDN for libraries
7. **Documentation**: Keep docstrings and inline comments updated

---

**Understanding this structure is key to maintaining and extending the CRM application.**
