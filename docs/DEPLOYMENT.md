# Production Deployment Guide

Complete guide for deploying Django CRM to production.

## 📋 Pre-Deployment Checklist

- [ ] All tests passing
- [ ] Code reviewed
- [ ] Database backups configured
- [ ] SSL/TLS certificate obtained
- [ ] Domain/DNS configured
- [ ] Environment variables prepared
- [ ] Static files configured
- [ ] Email service configured (optional)
- [ ] Monitoring tools setup
- [ ] Logging configured

## 🚀 Deployment Steps

### 1. Server Preparation

```bash
# Update system
sudo apt-get update
sudo apt-get upgrade -y

# Install required packages
sudo apt-get install -y \
    python3.11 \
    python3-pip \
    python3-venv \
    postgresql \
    postgresql-contrib \
    nginx \
    git \
    curl
```

### 2. Database Setup (PostgreSQL)

```bash
# Connect to PostgreSQL
sudo -u postgres psql

# Create database and user
CREATE DATABASE crm_production;
CREATE USER crm_user WITH PASSWORD 'secure_password';
ALTER ROLE crm_user SET client_encoding TO 'utf8';
ALTER ROLE crm_user SET default_transaction_isolation TO 'read committed';
ALTER ROLE crm_user SET default_transaction_deferrable TO on;
ALTER ROLE crm_user SET default_transaction_level TO 'read committed';
GRANT ALL PRIVILEGES ON DATABASE crm_production TO crm_user;
\q
```

### 3. Clone and Setup Application

```bash
# Create app directory
sudo mkdir -p /var/www/crm
cd /var/www/crm

# Clone repository
sudo git clone <your-repo-url> .

# Create virtual environment
sudo python3 -m venv venv
source venv/bin/activate

# Install dependencies
sudo pip install -r requirements.txt
sudo pip install gunicorn
```

### 4. Environment Configuration

```bash
# Create .env file
sudo nano .env

# Add production settings:
SECRET_KEY=your-secure-random-key-here
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com

DB_ENGINE=django.db.backends.postgresql
DB_NAME=crm_production
DB_USER=crm_user
DB_PASSWORD=secure_password
DB_HOST=localhost
DB_PORT=5432

SECURE_SSL_REDIRECT=True
SESSION_COOKIE_SECURE=True
CSRF_COOKIE_SECURE=True
SECURE_HSTS_SECONDS=31536000
SECURE_HSTS_INCLUDE_SUBDOMAINS=True
```

### 5. Django Setup

```bash
# Collect static files
python manage.py collectstatic --noinput

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser
```

### 6. Gunicorn Configuration

Create `/var/www/crm/gunicorn_config.py`:

```python
import multiprocessing

bind = "127.0.0.1:8000"
workers = multiprocessing.cpu_count() * 2 + 1
max_requests = 1000
max_requests_jitter = 50
timeout = 30
keepalive = 2
worker_class = "sync"
```

### 7. Systemd Service

Create `/etc/systemd/system/crm.service`:

```ini
[Unit]
Description=Django CRM Application
After=network.target
After=postgresql.service

[Service]
Type=notify
User=www-data
WorkingDirectory=/var/www/crm
ExecStart=/var/www/crm/venv/bin/gunicorn \
    --config /var/www/crm/gunicorn_config.py \
    --bind unix:/run/gunicorn.sock \
    crm_project.wsgi:application
ExecReload=/bin/kill -s HUP $MAINPID
KillMode=mixed
KillSignal=SIGTERM
Restart=always
RestartSec=10
StandardOutput=journal
StandardError=journal

[Install]
WantedBy=multi-user.target
```

Enable and start service:

```bash
sudo systemctl daemon-reload
sudo systemctl enable crm
sudo systemctl start crm
sudo systemctl status crm
```

### 8. Nginx Configuration

Create `/etc/nginx/sites-available/crm`:

```nginx
upstream gunicorn {
    server unix:/run/gunicorn.sock fail_timeout=0;
}

server {
    listen 80;
    server_name yourdomain.com www.yourdomain.com;
    
    # Redirect to HTTPS
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name yourdomain.com www.yourdomain.com;

    # SSL Certificate (Let's Encrypt)
    ssl_certificate /etc/letsencrypt/live/yourdomain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/yourdomain.com/privkey.pem;

    # SSL Configuration
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers HIGH:!aNULL:!MD5;
    ssl_prefer_server_ciphers on;

    client_max_body_size 10M;

    location /static/ {
        alias /var/www/crm/staticfiles/;
        expires 30d;
        add_header Cache-Control "public, immutable";
    }

    location /media/ {
        alias /var/www/crm/media/;
        expires 7d;
    }

    location / {
        proxy_pass http://gunicorn;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_redirect off;
    }
}
```

Enable site:

```bash
sudo ln -s /etc/nginx/sites-available/crm /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

### 9. SSL Certificate (Let's Encrypt)

```bash
# Install certbot
sudo apt-get install -y certbot python3-certbot-nginx

# Get certificate
sudo certbot certonly --nginx -d yourdomain.com -d www.yourdomain.com

# Auto-renewal (already configured)
sudo systemctl enable certbot.timer
```

### 10. Database Backups

Create backup script `/usr/local/bin/backup-crm.sh`:

```bash
#!/bin/bash
BACKUP_DIR="/backups/crm"
DATE=$(date +%Y%m%d_%H%M%S)

mkdir -p $BACKUP_DIR

# Backup PostgreSQL
pg_dump -U crm_user crm_production | gzip > $BACKUP_DIR/crm_db_$DATE.sql.gz

# Keep only last 30 days
find $BACKUP_DIR -name "*.sql.gz" -mtime +30 -delete

echo "Backup completed: crm_db_$DATE.sql.gz"
```

Add to crontab:

```bash
sudo crontab -e

# Add line:
0 2 * * * /usr/local/bin/backup-crm.sh
```

### 11. Monitoring and Logging

Monitor application status:

```bash
# View Gunicorn logs
sudo journalctl -u crm -f

# View Nginx logs
sudo tail -f /var/log/nginx/access.log
sudo tail -f /var/log/nginx/error.log
```

Setup logrotate for Gunicorn logs:

Create `/etc/logrotate.d/crm`:

```
/var/log/crm/*.log {
    daily
    missingok
    rotate 14
    compress
    delaycompress
    notifempty
    create 0640 www-data www-data
    sharedscripts
}
```

## 🔄 Deployment Updates

To deploy updates:

```bash
cd /var/www/crm
source venv/bin/activate

# Pull latest changes
git pull origin main

# Install new dependencies (if any)
pip install -r requirements.txt

# Collect static files
python manage.py collectstatic --noinput

# Run migrations
python manage.py migrate

# Restart application
sudo systemctl restart crm
```

## 🔐 Security Hardening

```bash
# Set proper permissions
sudo chown -R www-data:www-data /var/www/crm
sudo chmod -R 755 /var/www/crm
sudo chmod -R 755 /var/www/crm/staticfiles
sudo chmod 600 /var/www/crm/.env

# Fail2ban installation
sudo apt-get install -y fail2ban
sudo systemctl enable fail2ban
sudo systemctl start fail2ban

# UFW Firewall
sudo ufw enable
sudo ufw allow 22/tcp
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
```

## 📊 Monitoring

Install monitoring tools:

```bash
# Prometheus node exporter
sudo apt-get install -y prometheus-node-exporter

# Grafana for visualization
sudo apt-get install -y grafana-server
```

## 🆘 Troubleshooting

### Application Won't Start

```bash
# Check service status
sudo systemctl status crm

# View detailed logs
sudo journalctl -u crm -n 50

# Test Django
python manage.py check
```

### Database Connection Issues

```bash
# Test connection
psql -h localhost -U crm_user -d crm_production -c "SELECT 1"

# Check PostgreSQL status
sudo systemctl status postgresql
```

### Static Files Not Loading

```bash
# Recollect static files
python manage.py collectstatic --clear --noinput

# Check Nginx configuration
sudo nginx -t
```

## ✅ Post-Deployment

1. Test application functionality
2. Verify SSL certificate
3. Check email notifications (if enabled)
4. Monitor application logs
5. Setup automated backups
6. Configure monitoring alerts
7. Document access procedures
8. Setup disaster recovery plan

## 📞 Support

For deployment issues, contact your hosting provider or Django community.

---

**Deployment Successful! 🎉**
