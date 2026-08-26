# Django CRM Application

A production-ready Customer Relationship Management (CRM) system built with Django, Bootstrap, and Chart.js.

## 📋 Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Documentation](#documentation)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Running the Application](#running-the-application)
- [Database Setup](#database-setup)
- [API Documentation](#api-documentation)
- [Project Structure](#project-structure)
- [Deployment](#deployment)
- [Contributing](#contributing)

## 📚 Documentation

**All installation manuals and guides are organized in the [`docs/`](docs/) folder.**

**Quick Links:**
- 🚀 [Quick Start Guide](docs/QUICKSTART.md) - Get running in 5 minutes
- 📖 [Installation Help](docs/INSTALLATION_HELP.md) - Detailed setup instructions
- 🔧 [Installation Troubleshooting](docs/INSTALL_FIXED.md) - Fix common issues
- 📋 [Documentation Index](docs/INDEX.md) - Complete guide to all documentation
- 🏗️ [Project Structure](docs/PROJECT_STRUCTURE.md) - Understand the codebase
- 🚢 [Deployment Guide](docs/DEPLOYMENT.md) - Deploy to production
- ✨ [Senior Features](docs/SENIOR_FEATURES.md) - Learn about enterprise capabilities
- 📊 [Project Analysis](docs/PROJECT_ANALYSIS.md) - Code quality & production readiness
- 🤝 [Contributing](docs/CONTRIBUTING.md) - Contribution guidelines

## ✨ Features

### Core CRM Functionality
- **Company Management**: Track companies, industries, revenue, and employee count
- **Contact Management**: Manage contacts with detailed information and social media links
- **Deal Tracking**: Monitor sales opportunities through various stages
- **Activity Logging**: Record emails, calls, meetings, and notes
- **Task Management**: Create and assign tasks to team members
- **Sales Pipeline**: Visualize deal stages and revenue forecasts

### Dashboard
- Real-time key metrics (companies, contacts, deals)
- Revenue tracking (pipeline value vs. actual)
- Deal stage breakdown with Chart.js visualizations
- Upcoming tasks and recent activities

### API
- RESTful API with Django REST Framework
- Full CRUD operations on all models
- Pagination and filtering support
- User authentication and permissions

### User Interface
- Modern Bootstrap 5 design
- Responsive layout with sidebar navigation
- Search and filtering capabilities
- Pagination for data-heavy views
- Interactive forms with validation

## 🛠 Tech Stack

### Backend
- **Django 4.2**: Web framework
- **Django REST Framework**: API development
- **PostgreSQL/MySQL**: Database (SQLite for development)
- **Python 3.8+**: Programming language

### Frontend
- **Bootstrap 5**: CSS framework
- **Chart.js 4.4**: Data visualization
- **Font Awesome 6**: Icon library
- **HTML5/CSS3/JavaScript**: Frontend technologies

### Additional Tools
- **python-decouple**: Environment configuration
- **Pillow**: Image processing
- **Celery**: Asynchronous task queue (optional)
- **Redis**: Caching and message broker (optional)

## � Installation

### Quick Start (5 Minutes)

See **[QUICKSTART.md](QUICKSTART.md)** for fastest setup. Basic setup:

```bash
cd ~/Desktop/crm_system
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Then visit http://localhost:8000

### Installation Issues?

If you encounter errors during `pip install`:
- See **[INSTALLATION_HELP.md](INSTALLATION_HELP.md)** for troubleshooting
- Common issues: SSL errors, PostgreSQL driver problems
- Quick fix: Use minimal requirements: `pip install -r requirements-minimal.txt`

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment (recommended)
- PostgreSQL or MySQL (optional, SQLite for development)
- Git

## 🚀 Installation

### 1. Clone the Repository

```bash
cd /path/to/django\ project
```

### 2. Create Virtual Environment

```bash
python -m venv venv

# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Environment Setup

```bash
# Copy the example environment file
cp .env.example .env

# Edit .env with your configuration
nano .env
```

## ⚙️ Configuration

### Environment Variables

Key environment variables in `.env`:

```
SECRET_KEY=your-secret-key-here
DEBUG=True|False
ALLOWED_HOSTS=localhost,127.0.0.1

# Database
DB_ENGINE=django.db.backends.sqlite3|postgresql|mysql
DB_NAME=db_name
DB_USER=db_user
DB_PASSWORD=db_password
DB_HOST=localhost
DB_PORT=5432

# CORS
CORS_ALLOWED_ORIGINS=http://localhost:3000
```

### Database Selection

#### SQLite (Default - Development)
```bash
# No additional setup needed, uses db.sqlite3
```

#### PostgreSQL (Production)
```bash
# .env configuration
DB_ENGINE=django.db.backends.postgresql
DB_NAME=crm_database
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

#### MySQL (Production)
```bash
# .env configuration
DB_ENGINE=django.db.backends.mysql
DB_NAME=crm_database
DB_USER=root
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=3306
```

## 🏃 Running the Application

### 1. Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 2. Create Superuser

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin account.

### 3. Run Development Server

```bash
python manage.py runserver
```

The application will be available at `http://localhost:8000`

### Access Points

- **Main Application**: http://localhost:8000
- **Admin Panel**: http://localhost:8000/admin
- **API Root**: http://localhost:8000/api/

## 💾 Database Setup

### Initial Setup

```bash
# Create migrations
python manage.py makemigrations crm_app

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Collect static files (for production)
python manage.py collectstatic --noinput
```

### Creating Sample Data

```bash
# Access the Django shell
python manage.py shell

# Create sample company
from crm_app.models import Company
from django.contrib.auth.models import User

user = User.objects.first()
company = Company.objects.create(
    name="Acme Corporation",
    industry="Technology",
    status="customer",
    email="contact@acme.com",
    owner=user
)
```

## 📡 API Documentation

### Authentication

All API endpoints require authentication. Use session authentication or token authentication.

```bash
# Login
curl -X POST http://localhost:8000/api-auth/login/ \
  -d "username=admin&password=password"
```

### API Endpoints

#### Companies
- `GET /api/companies/` - List all companies
- `POST /api/companies/` - Create company
- `GET /api/companies/{id}/` - Get company details
- `PUT /api/companies/{id}/` - Update company
- `DELETE /api/companies/{id}/` - Delete company

#### Contacts
- `GET /api/contacts/` - List all contacts
- `POST /api/contacts/` - Create contact
- `GET /api/contacts/{id}/` - Get contact details
- `PUT /api/contacts/{id}/` - Update contact
- `DELETE /api/contacts/{id}/` - Delete contact

#### Deals
- `GET /api/deals/` - List all deals
- `POST /api/deals/` - Create deal
- `GET /api/deals/{id}/` - Get deal details
- `PUT /api/deals/{id}/` - Update deal
- `DELETE /api/deals/{id}/` - Delete deal

#### Activities
- `GET /api/activities/` - List all activities
- `POST /api/activities/` - Create activity
- `GET /api/activities/{id}/` - Get activity details
- `PUT /api/activities/{id}/` - Update activity
- `DELETE /api/activities/{id}/` - Delete activity

#### Tasks
- `GET /api/tasks/` - List all tasks
- `POST /api/tasks/` - Create task
- `GET /api/tasks/{id}/` - Get task details
- `PUT /api/tasks/{id}/` - Update task
- `DELETE /api/tasks/{id}/` - Delete task

### Example API Request

```bash
# Get all companies
curl -X GET http://localhost:8000/api/companies/ \
  -H "Authorization: Bearer your_token"

# Create a company
curl -X POST http://localhost:8000/api/companies/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer your_token" \
  -d '{
    "name": "Tech Corp",
    "industry": "Technology",
    "status": "prospect",
    "email": "contact@techcorp.com"
  }'
```

## 📁 Project Structure

```
django project/
├── crm_project/           # Main project configuration
│   ├── settings.py        # Django settings
│   ├── urls.py            # Main URL routing
│   ├── wsgi.py            # WSGI configuration
│   └── __init__.py
├── crm_app/               # CRM application
│   ├── models.py          # Database models
│   ├── views.py           # View logic
│   ├── urls.py            # App URL routing
│   ├── serializers.py     # DRF serializers
│   ├── admin.py           # Admin interface
│   ├── apps.py            # App configuration
│   ├── templates/         # HTML templates
│   │   └── crm_app/
│   │       ├── base.html
│   │       ├── dashboard.html
│   │       ├── company_list.html
│   │       ├── company_detail.html
│   │       ├── contact_list.html
│   │       ├── contact_detail.html
│   │       ├── deal_list.html
│   │       └── deal_detail.html
│   └── static/            # Static files (CSS, JS, images)
├── manage.py              # Django management script
├── requirements.txt       # Python dependencies
├── .env.example           # Environment variables template
└── README.md              # This file
```

## 🚢 Deployment

### Production Deployment

#### 1. Update Settings

```python
# crm_project/settings.py
DEBUG = False
ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']
SECRET_KEY = 'your-secret-production-key'
```

#### 2. Use Production Database

Switch from SQLite to PostgreSQL or MySQL in `.env`:

```bash
DB_ENGINE=django.db.backends.postgresql
DB_NAME=crm_prod
DB_USER=crm_user
DB_PASSWORD=secure_password
DB_HOST=db.yourdomain.com
```

#### 3. Collect Static Files

```bash
python manage.py collectstatic --noinput
```

#### 4. Run Migrations

```bash
python manage.py migrate --database default
```

#### 5. Deploy with Gunicorn

```bash
# Install Gunicorn
pip install gunicorn

# Run with Gunicorn
gunicorn crm_project.wsgi:application --bind 0.0.0.0:8000 --workers 4
```

#### 6. Setup Nginx (Reverse Proxy)

```nginx
server {
    listen 80;
    server_name yourdomain.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /static/ {
        alias /path/to/staticfiles/;
    }

    location /media/ {
        alias /path/to/media/;
    }
}
```

#### 7. Use Systemd for Service Management

Create `/etc/systemd/system/crm.service`:

```ini
[Unit]
Description=Django CRM Application
After=network.target

[Service]
Type=notify
User=www-data
WorkingDirectory=/path/to/django/project
ExecStart=/path/to/venv/bin/gunicorn crm_project.wsgi:application --bind unix:/run/gunicorn.sock
Restart=always

[Install]
WantedBy=multi-user.target
```

### Environment-Specific Configuration

#### Development
```bash
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

#### Staging
```bash
DEBUG=False
ALLOWED_HOSTS=staging.yourdomain.com
SECURE_SSL_REDIRECT=True
```

#### Production
```bash
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
SECURE_SSL_REDIRECT=True
SECURE_HSTS_SECONDS=31536000
SECURE_HSTS_INCLUDE_SUBDOMAINS=True
```

## 🔐 Security Considerations

1. **Environment Variables**: Never commit `.env` files with sensitive data
2. **Secret Key**: Generate a strong SECRET_KEY for production
3. **HTTPS**: Always use HTTPS in production
4. **Database**: Use strong passwords and connection strings
5. **CORS**: Configure CORS_ALLOWED_ORIGINS carefully
6. **Firewall**: Restrict database access to application servers
7. **Backups**: Implement regular database backups
8. **Updates**: Keep Django and dependencies updated

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 📧 Support

For support, email support@crm.example.com or open an issue in the repository.

## 🎯 Future Enhancements

- [ ] Mobile application (React Native)
- [ ] Advanced reporting and analytics
- [ ] Email integration
- [ ] Calendar synchronization
- [ ] Workflow automation
- [ ] AI-powered lead scoring
- [ ] Multi-language support
- [ ] Dark mode
- [ ] Custom fields per CRM object
- [ ] Bulk import/export functionality

## 📚 Additional Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [Bootstrap Documentation](https://getbootstrap.com/docs/)
- [Chart.js Documentation](https://www.chartjs.org/docs/)

---

**Happy CRM-ing! 🚀**
