# Installation Troubleshooting Guide

This guide helps resolve common installation issues.

## 🔴 Network/SSL Errors

### Error: SSL Certificate Verification Failed

```
SSLError(SSLCertVerificationError(...))
```

**Solutions:**

#### Solution 1: Use Trusted Hosts
```bash
pip install --trusted-host pypi.python.org \
    --trusted-host files.pythonhosted.org \
    -r requirements.txt
```

#### Solution 2: Upgrade pip and Use a Different Index
```bash
pip install --upgrade pip setuptools wheel
pip install -i https://mirrors.aliyun.com/pypi/simple/ -r requirements.txt
```

#### Solution 3: Install Packages Individually
```bash
pip install Django==4.2.7
pip install djangorestframework==3.14.0
pip install django-cors-headers==4.3.1
pip install python-decouple==3.8
pip install Pillow==10.1.0
```

#### Solution 4: Disable SSL Verification (Last Resort)
```bash
pip install --trusted-host pypi.org --trusted-host files.pythonhosted.org \
    --index-url https://pypi.org/simple/ \
    -r requirements.txt
```

### Error: Proxy Error or Connection Timeout

**Solutions:**

```bash
# Try with longer timeout
pip install --default-timeout=1000 -r requirements.txt

# Or use a different PyPI mirror
pip install -i https://pypi.org/simple/ -r requirements.txt
```

## 🔴 Python/Virtual Environment Issues

### Error: python: command not found

```bash
# Check your Python version
python3 --version

# Use python3 instead of python
python3 -m venv venv
source venv/bin/activate
python3 -m pip install -r requirements.txt
```

### Error: venv module not found

```bash
# On macOS with Homebrew
brew install python@3.11

# On Ubuntu/Debian
sudo apt-get install python3-venv

# Then create virtual environment
python3 -m venv venv
```

### Error: Virtual environment not activated

```bash
# Make sure to activate before installing
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# Verify activation (should show (venv) prefix)
pip --version
```

## 🔴 PostgreSQL Installation Issues

### Error: pg_config executable not found

This was your original error. **Solutions:**

#### macOS with Homebrew:
```bash
# Install PostgreSQL
brew install postgresql@15

# Start PostgreSQL service
brew services start postgresql@15

# Now install Python driver
pip install psycopg2-binary
```

#### macOS without Homebrew:
```bash
# Option 1: Use pre-built binary (recommended)
pip install psycopg2-binary

# Option 2: Install PostgreSQL from postgres.app
# Download from https://postgresapp.com/

# Option 3: Use Docker
docker run --name postgres -e POSTGRES_PASSWORD=postgres -d postgres:15
```

#### Ubuntu/Debian:
```bash
# Install PostgreSQL development headers
sudo apt-get install postgresql postgresql-contrib postgresql-dev

# Install Python driver
pip install psycopg2-binary
```

## 🟢 Minimal Installation (Skip Databases for Now)

If you're having trouble with database drivers, just install core packages:

```bash
pip install Django==4.2.7
pip install djangorestframework==3.14.0
pip install django-cors-headers==4.3.1
pip install python-decouple==3.8
pip install Pillow==10.1.0
```

Then test if Django works:

```bash
python manage.py --version
```

## 🟢 Database Setup Later

Once core packages work, add database support when needed:

```bash
# For PostgreSQL (after installing PostgreSQL)
pip install psycopg2-binary

# For MySQL
pip install mysqlclient
```

## ✅ Verify Installation

After installation, verify everything works:

```bash
# Test Django
python manage.py --version

# Test Django REST Framework
python -c "import rest_framework; print(rest_framework.__version__)"

# Test other packages
python -c "from decouple import config; print('decouple OK')"
python -c "from PIL import Image; print('Pillow OK')"
python -c "from corsheaders.conf import default_methods; print('CORS OK')"
```

## 🔧 Quick Install Commands

### Fastest Option (Skip databases, install later)
```bash
python3 -m venv venv
source venv/bin/activate
pip install Django==4.2.7 djangorestframework==3.14.0 django-cors-headers==4.3.1 python-decouple==3.8 Pillow==10.1.0
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

### With Trusted Hosts (Good for Corporate Networks)
```bash
python3 -m venv venv
source venv/bin/activate
pip install --trusted-host pypi.python.org --trusted-host files.pythonhosted.org -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

### With Docker (Avoid Installation Headaches)
```bash
docker-compose up -d
# Creates database, installs dependencies, starts app
# Visit http://localhost:8000
```

## 📋 Common Issues Summary

| Issue | Solution |
|-------|----------|
| SSL/Certificate Error | Use `--trusted-host` flag or different PyPI mirror |
| psycopg2 build fails | Use `psycopg2-binary` or install PostgreSQL first |
| Network timeout | Increase timeout: `--default-timeout=1000` |
| Python not found | Use `python3` instead of `python` |
| venv not activated | Run activate script first |
| pip cache issues | Use `--no-cache-dir` flag |

## 🆘 Still Having Issues?

1. **Check Python version**: `python3 --version` (need 3.8+)
2. **Verify venv activated**: Should show `(venv)` in terminal
3. **Check internet connection**: Try `ping 8.8.8.8`
4. **Try minimal install**: Install only core Django packages first
5. **Use Docker**: Avoid local installation completely with Docker
6. **Read full logs**: Check complete error message for clues

## 📞 Getting Help

- **Django Documentation**: https://docs.djangoproject.com/
- **Django REST Framework**: https://www.django-rest-framework.org/
- **Stack Overflow**: Tag your question with `django` and `django-rest-framework`
- **GitHub Issues**: Report issues in the project repository

---

**Remember**: Start with a clean virtual environment and minimal packages. Add database drivers only when needed!
