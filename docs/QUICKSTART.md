# Quick Start Guide

Get your Django CRM up and running in minutes!

## 🚀 Quick Start (5 minutes)

### Option 1: Traditional Setup (with SQLite - No Database Install)

```bash
# 1. Navigate to project directory
cd ~/Desktop/crm_system

# 2. Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 3. Install dependencies (SQLite - no database drivers needed)
pip install -r requirements.txt

# 4. Setup environment
cp .env.example .env

# 5. Create database and superuser
python manage.py migrate
python manage.py createsuperuser

# 6. Start development server
python manage.py runserver
```

Visit: http://localhost:8000

**Note**: This uses SQLite by default, perfect for development. To use PostgreSQL/MySQL later, see "Database Configuration" section below.

### Option 1b: If you encounter SSL/Network errors:

```bash
# Try with --trusted-host flag
pip install --trusted-host pypi.python.org --trusted-host files.pythonhosted.org -r requirements.txt

# Or use Homebrew to install Python packages individually
pip install --upgrade pip setuptools wheel
pip install Django==4.2.7
pip install djangorestframework==3.14.0
pip install django-cors-headers==4.3.1
pip install python-decouple==3.8
pip install Pillow==10.1.0
```

### Option 2: Docker Setup (Recommended)

```bash
# 1. Make sure Docker and Docker Compose are installed

# 2. Run Docker Compose
docker-compose up -d

# 3. Create superuser (optional, for admin access)
docker-compose exec web python manage.py createsuperuser
```

Visit: http://localhost:8000

### Option 3: Automated Setup Script

```bash
# On macOS/Linux
chmod +x setup.sh
./setup.sh

# Follow the prompts
```

## 🔑 Default Login

After setup, access the admin panel:
- URL: http://localhost:8000/admin
- Username: admin (or your created username)
- Password: (the password you set)

## 📱 First Steps

1. **Create a Company**
   - Navigate to "Companies" → "Add Company"
   - Fill in company details
   - Save

2. **Add a Contact**
   - Navigate to "Contacts" → "Add Contact"
   - Link to your company
   - Save

3. **Create a Deal**
   - Navigate to "Deals" → "Add Deal"
   - Set amount, stage, and probability
   - Save

4. **View Dashboard**
   - Check the dashboard for metrics
   - See charts and pipeline overview

## 🔧 Database Configuration

### SQLite (Default - Already Working)
No additional setup needed. Your development database is ready to go!

### PostgreSQL (For Production or Team Development)

**On macOS:**
```bash
# Install PostgreSQL using Homebrew
brew install postgresql@15
brew services start postgresql@15

# Install Python PostgreSQL driver
pip install psycopg2-binary

# Update .env file
DB_ENGINE=django.db.backends.postgresql
DB_NAME=crm_db
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432

# Run migrations
python manage.py migrate
```

**On Linux:**
```bash
sudo apt-get install postgresql postgresql-contrib
pip install psycopg2-binary
# Then update .env as above and run: python manage.py migrate
```

### MySQL (Alternative Database Option)

```bash
# Install Python MySQL driver
pip install mysqlclient

# Update .env file
DB_ENGINE=django.db.backends.mysql
DB_NAME=crm_db
DB_USER=root
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=3306

# Run migrations
python manage.py migrate
```

## 🔧 Configuration

### Enable Debug Mode

Edit `.env`:
```bash
DEBUG=True  # Development only!
```

## 🛠 Useful Commands

```bash
# Create migrations
python manage.py makemigrations crm_app

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Access Django shell
python manage.py shell

# Run tests (if available)
python manage.py test

# Collect static files
python manage.py collectstatic --noinput

# Start development server with debug
python manage.py runserver 0.0.0.0:8000
```

## 📊 API Quick Start

### Get an Auth Token (if using token auth)

```bash
curl -X POST http://localhost:8000/api-auth/login/ \
  -d "username=admin&password=password"
```

### Get Companies

```bash
curl -X GET http://localhost:8000/api/companies/ \
  -H "Authorization: Token YOUR_TOKEN"
```

### Create a Company

```bash
curl -X POST http://localhost:8000/api/companies/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Token YOUR_TOKEN" \
  -d '{
    "name": "Acme Corp",
    "industry": "Technology",
    "status": "prospect",
    "email": "contact@acme.com"
  }'
```

## 🐛 Troubleshooting

### Port Already in Use
```bash
# Use a different port
python manage.py runserver 8001
```

### Database Locked
```bash
# Remove and recreate database
rm db.sqlite3
python manage.py migrate
python manage.py createsuperuser
```

### Missing Dependencies
```bash
# Reinstall all dependencies
pip install -r requirements.txt --force-reinstall
```

### Permission Denied (on Unix)
```bash
# Make setup script executable
chmod +x setup.sh
```

## 📚 Next Steps

1. **Explore the Admin Panel**: http://localhost:8000/admin
2. **Read Full Documentation**: See [README.md](README.md)
3. **Customize Models**: Edit `crm_app/models.py`
4. **Add Custom Fields**: Extend the models
5. **Deploy to Production**: Follow deployment guide in README.md

## 🆘 Getting Help

- Check the full [README.md](README.md)
- Review Django documentation: https://docs.djangoproject.com/
- Check Django REST Framework: https://www.django-rest-framework.org/

---

**You're all set! Happy CRM-ing! 🎉**
