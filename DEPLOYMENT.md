# 🚀 Deployment Guide

This guide covers deploying your Airbnb Clone application to various platforms.

## 📋 Prerequisites

- Updated `.env` file with production values
- GitHub repository created
- Supabase PostgreSQL database credentials

## 🌐 Deployment Options

### 1. Heroku Deployment

#### Setup Steps:

1. **Install Heroku CLI**
   ```bash
   # Windows
   choco install heroku-cli
   
   # macOS
   brew tap heroku/brew && brew install heroku
   ```

2. **Create Heroku App**
   ```bash
   heroku login
   heroku create your-app-name
   ```

3. **Set Environment Variables**
   ```bash
   heroku config:set DB_ENGINE=django.db.backends.postgresql
   heroku config:set DB_NAME=postgres
   heroku config:set DB_USER=postgres
   heroku config:set DB_PASSWORD=dq4ytR4VB4tyFOTn
   heroku config:set DB_HOST=db.xviewcbkdtogorfyuawe.supabase.co
   heroku config:set DB_PORT=5432
   heroku config:set DEBUG=False
   heroku config:set SECRET_KEY=your-secret-key-here
   heroku config:set ALLOWED_HOSTS=your-app-name.herokuapp.com
   ```

4. **Deploy**
   ```bash
   git push heroku main
   ```

5. **Run Migrations**
   ```bash
   heroku run python manage.py migrate
   heroku run python manage.py createsuperuser
   ```

6. **View Logs**
   ```bash
   heroku logs --tail
   ```

---

### 2. Docker Deployment

#### Local Docker Testing:

```bash
# Build image
docker build -t airbnb-clone .

# Run container
docker run -d \
  -e DB_ENGINE=django.db.backends.postgresql \
  -e DB_NAME=postgres \
  -e DB_USER=postgres \
  -e DB_PASSWORD=password \
  -e DB_HOST=db.xviewcbkdtogorfyuawe.supabase.co \
  -e DB_PORT=5432 \
  -e DEBUG=False \
  -p 8000:8000 \
  airbnb-clone
```

#### Docker Compose (Production):

```bash
# Copy .env.example to .env and update values
cp .env.example .env

# Start services
docker-compose -f docker-compose.prod.yml up -d

# Run migrations
docker-compose -f docker-compose.prod.yml exec web python manage.py migrate

# Create superuser
docker-compose -f docker-compose.prod.yml exec web python manage.py createsuperuser
```

---

### 3. AWS EC2 Deployment

#### Instance Setup:

1. **Launch EC2 Instance**
   - Ubuntu 22.04 LTS
   - Security group with ports 80, 443, 22 open

2. **Connect and Install**
   ```bash
   sudo apt update && sudo apt upgrade -y
   sudo apt install -y python3.11 python3-pip git nginx postgresql-client
   
   # Clone repository
   git clone <your-repo-url>
   cd hotel-room
   
   # Create virtual environment
   python3 -m venv venv
   source venv/bin/activate
   
   # Install dependencies
   pip install -r requirements.txt
   ```

3. **Configure Nginx**
   ```bash
   sudo cp nginx.conf /etc/nginx/sites-available/airbnb
   sudo ln -s /etc/nginx/sites-available/airbnb /etc/nginx/sites-enabled/
   sudo systemctl restart nginx
   ```

4. **Setup Gunicorn Service**
   ```bash
   # Create /etc/systemd/system/gunicorn.service
   [Unit]
   Description=Gunicorn application server
   After=network.target
   
   [Service]
   Type=notify
   User=ubuntu
   WorkingDirectory=/home/ubuntu/hotel-room
   Environment="PATH=/home/ubuntu/hotel-room/venv/bin"
   ExecStart=/home/ubuntu/hotel-room/venv/bin/gunicorn \
     --workers 4 \
     --bind unix:/home/ubuntu/hotel-room/gunicorn.sock \
     airbnb_clone.wsgi:application
   
   [Install]
   WantedBy=multi-user.target
   ```

5. **Enable and Start**
   ```bash
   sudo systemctl daemon-reload
   sudo systemctl enable gunicorn
   sudo systemctl start gunicorn
   ```

---

### 4. DigitalOcean App Platform

1. **Connect GitHub Repository**
2. **Set Environment Variables**
3. **Configure Build**
   - Build command: `pip install -r requirements.txt && python manage.py collectstatic --noinput`
   - Run command: `gunicorn airbnb_clone.wsgi:application`

---

### 5. Google Cloud Run (Serverless)

```bash
# Build and push image
gcloud builds submit --tag gcr.io/PROJECT_ID/airbnb-clone

# Deploy
gcloud run deploy airbnb-clone \
  --image gcr.io/PROJECT_ID/airbnb-clone \
  --platform managed \
  --region us-central1 \
  --set-env-vars DB_ENGINE=django.db.backends.postgresql,...
```

---

### 6. PythonAnywhere

1. **Create Account** at pythonywhere.com
2. **Upload Files** via Web interface
3. **Create Virtual Environment**
4. **Configure Web App**
5. **Set Environment Variables**
6. **Run Migrations**

---

## 🔒 SSL/TLS Certificate Setup

### Using Let's Encrypt with Certbot:

```bash
sudo apt install certbot python3-certbot-nginx
sudo certbot certonly --nginx -d your-domain.com
```

### Update Nginx:

```nginx
server {
    listen 443 ssl http2;
    ssl_certificate /etc/letsencrypt/live/your-domain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/your-domain.com/privkey.pem;
}
```

---

## 📊 Monitoring & Logging

### Application Logs:

```bash
# Heroku
heroku logs --tail

# Docker
docker logs <container-id>

# Systemd
journalctl -u gunicorn -f
```

### Database Monitoring:

```bash
# Connect to Supabase
psql -h db.xviewcbkdtogorfyuawe.supabase.co \
     -U postgres \
     -d postgres
```

---

## 🔄 CI/CD with GitHub Actions

The `.github/workflows/django-ci-cd.yml` file automatically:

1. ✅ Runs tests on every push
2. ✅ Checks code quality
3. ✅ Deploys to Heroku on main branch

**Setup GitHub Secrets:**

```
HEROKU_API_KEY: <your-api-key>
HEROKU_EMAIL: <your-email>
HEROKU_APP_NAME: <app-name>
```

---

## 🆘 Troubleshooting

### Port Already in Use:
```bash
# Linux/Mac
lsof -i :8000
kill -9 <PID>

# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

### Database Connection Error:
```bash
# Test connection
python manage.py dbshell
```

### Static Files Missing:
```bash
python manage.py collectstatic --clear --noinput
```

### Permission Denied:
```bash
chmod +x manage.py
chmod -R 755 staticfiles/
```

---

## 📈 Performance Optimization

1. **Enable Caching**
   ```python
   CACHES = {
       'default': {
           'BACKEND': 'django.core.cache.backends.redis.RedisCache',
           'LOCATION': 'redis://127.0.0.1:6379/1',
       }
   }
   ```

2. **Database Connection Pooling**
   ```python
   DATABASES = {
       'default': {
           ...
           'CONN_MAX_AGE': 600,
        }
   }
   ```

3. **Minify CSS/JS**
   ```bash
   pip install django-compressor
   ```

---

## 🔐 Security Checklist

- [ ] `DEBUG = False` in production
- [ ] `SECRET_KEY` is unique and secure
- [ ] `ALLOWED_HOSTS` configured correctly
- [ ] HTTPS/SSL enabled
- [ ] Database credentials in environment variables
- [ ] `.env` file in `.gitignore`
- [ ] Security headers configured (in nginx.conf)
- [ ] CORS settings configured if needed
- [ ] Rate limiting implemented
- [ ] Regular backups enabled

---

## 📞 Support

For deployment issues:
1. Check logs first
2. Verify environment variables
3. Review the README.md
4. Check Django documentation
5. File an issue in the repository

---

**Happy Deploying! 🚀**
