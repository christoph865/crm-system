# Django CRM Application

A production-ready Customer Relationship Management system built with Django, Bootstrap, and Chart.js.

## Quick Start

Get running in 5 minutes:

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Visit http://localhost:8000 and login with your superuser credentials.

Full setup guide: [docs/QUICKSTART.md](docs/QUICKSTART.md)

## Features

Core CRM Functionality:
- Company Management - Track companies, industries, revenue
- Contact Management - Store contact details and relationships
- Deal Tracking - Monitor sales opportunities and pipeline
- Activity Logging - Record calls, emails, meetings, notes
- Task Management - Assign and track team tasks
- Dashboard - Real-time metrics and analytics

Technical Features:
- RESTful API with Django REST Framework
- Role-Based Access Control (Admin, Manager, Sales Rep, Viewer)
- Audit Logging for compliance (GDPR/CCPA)
- Asynchronous Tasks with Celery
- Redis Caching with fallback
- Comprehensive Test Suite (40+ tests)
- CI/CD Pipeline with GitHub Actions
- Security Headers and Rate Limiting

## Screenshots

**Login Screen**
![Login](screenshots/Bildschirmfoto%202026-08-27%20um%2010.44.40.png)

**Dashboard & Analytics**
![Dashboard](screenshots/Bildschirmfoto%202026-08-27%20um%2010.34.04.png)

**Company Management**
![Company List](screenshots/Bildschirmfoto%202026-08-27%20um%2010.34.24.png)

**Contact Management**
![Contact Details](screenshots/Bildschirmfoto%202026-08-27%20um%2010.34.38.png)

**Deal Tracking**
![Deal List](screenshots/Bildschirmfoto%202026-08-27%20um%2010.34.52.png)

## Requirements

- Python 3.8+
- Django 4.2
- PostgreSQL or MySQL (SQLite for development)
- Redis (optional, for caching)
- Celery (optional, for async tasks)

## Installation

### Clone Repository

```bash
git clone https://github.com/christoph865/crm-system.git
cd crm-system
```

### Setup Environment

```bash
python -m venv venv
source venv/bin/activate

cp .env.example .env
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Database

Edit `.env` file with your database settings:

```
DB_ENGINE=django.db.backends.sqlite3  # For development
# OR for PostgreSQL:
# DB_ENGINE=django.db.backends.postgresql
# DB_NAME=your_db_name
# DB_USER=your_user
# DB_PASSWORD=your_password
```

### Initialize Database

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Configuration

Key environment variables in `.env`:

```
SECRET_KEY=your-secret-key
DEBUG=True|False
ALLOWED_HOSTS=localhost,127.0.0.1

# Database
DB_ENGINE=django.db.backends.sqlite3
DB_NAME=db.sqlite3

# Redis (optional)
REDIS_URL=redis://localhost:6379/0
```

For production deployment, see [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md).

## API Endpoints

Authentication required for all endpoints.

Companies:
- GET /api/companies/ - List all companies
- POST /api/companies/ - Create company
- GET /api/companies/{id}/ - Get company details
- PATCH /api/companies/{id}/ - Update company
- DELETE /api/companies/{id}/ - Delete company

Contacts:
- GET /api/contacts/ - List contacts
- POST /api/contacts/ - Create contact
- GET /api/contacts/{id}/ - Get contact details
- PATCH /api/contacts/{id}/ - Update contact
- DELETE /api/contacts/{id}/ - Delete contact

Deals:
- GET /api/deals/ - List deals
- POST /api/deals/ - Create deal
- GET /api/deals/{id}/ - Get deal details
- PATCH /api/deals/{id}/ - Update deal
- DELETE /api/deals/{id}/ - Delete deal

All endpoints support filtering, searching, and pagination.

## Project Structure

```
crm-system/
├── crm_app/
│   ├── models.py           # Database models
│   ├── views.py            # View logic
│   ├── serializers.py      # API serializers
│   ├── urls.py             # URL routing
│   ├── middleware.py       # Security middleware
│   ├── roles.py            # RBAC system
│   ├── tasks.py            # Celery tasks
│   └── templates/          # HTML templates
├── crm_project/
│   ├── settings.py         # Django settings
│   ├── urls.py             # URL configuration
│   └── wsgi.py             # WSGI configuration
├── docs/                   # Documentation
├── tests/                  # Test suite
├── requirements.txt        # Dependencies
└── manage.py              # Django CLI
```

For detailed structure, see [docs/PROJECT_STRUCTURE.md](docs/PROJECT_STRUCTURE.md).

## Documentation

Complete documentation is in the docs folder:

- QUICKSTART.md - 5-minute setup guide
- INSTALLATION_HELP.md - Troubleshooting
- DEPLOYMENT.md - Production deployment
- PROJECT_STRUCTURE.md - Codebase overview
- SENIOR_FEATURES.md - Enterprise features
- PROJECT_ANALYSIS.md - Code quality assessment
- CONTRIBUTING.md - Contribution guidelines

Start with [docs/INDEX.md](docs/INDEX.md) for complete documentation index.

## Testing

Run the test suite:

```bash
# Install test tools
pip install pytest pytest-django pytest-cov

# Run tests
pytest

# With coverage report
pytest --cov=crm_app --cov-report=html
```

40+ automated tests covering CRUD operations, permissions, and API endpoints.

## Deployment

### Using Docker

```bash
docker build -t crm-system .
docker run -p 8000:8000 -e SECRET_KEY=your-key crm-system
```

### Using Gunicorn

```bash
pip install gunicorn
gunicorn crm_project.wsgi:application --bind 0.0.0.0:8000
```

For full deployment guide, see [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md).

## Security

Implemented security features:

- CSRF protection (Django built-in)
- SQL injection prevention (ORM)
- XSS protection via template escaping
- Security headers (CSP, HSTS, X-Frame-Options)
- Password validation and hashing
- Rate limiting on API (100/hr anon, 1000/hr auth)
- Audit logging of all changes
- Role-based access control

## Performance

- Query optimization (select_related, prefetch_related)
- Redis caching layer
- Celery async tasks
- Dashboard: 100+ queries reduced to 4

## Support

For issues or questions:

1. Check [docs/INSTALLATION_HELP.md](docs/INSTALLATION_HELP.md) for common issues
2. Review [docs/PROJECT_STRUCTURE.md](docs/PROJECT_STRUCTURE.md) for codebase information
3. See [docs/CONTRIBUTING.md](docs/CONTRIBUTING.md) for contribution guidelines

## License

MIT License - See LICENSE file for details.

## Status

Production-Ready - Ready for deployment and use in production environments.

---

For more information, visit the documentation folder: [docs/](docs/)
