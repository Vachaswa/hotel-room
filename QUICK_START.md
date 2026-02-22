# 🚀 QUICK START DEPLOYMENT GUIDE

## ⚡ 60-Second Setup

### 1. Push to GitHub (2 minutes)
```bash
# Go to https://github.com/new → Create "hotel-room" repository

cd "c:\Users\Anurag Vachaswa OMEN\OneDrive\Documents\hotel-room"
git remote add origin https://github.com/YOUR_USERNAME/hotel-room.git
git branch -M main
git push -u origin main
```

### 2. Deploy to Heroku (5 minutes)
```bash
# Install Heroku CLI: https://devcenter.heroku.com/articles/heroku-cli

heroku login
heroku create your-app-name
heroku config:set DB_HOST=db.xviewcbkdtogorfyuawe.supabase.co \
  DB_NAME=postgres \
  DB_USER=postgres \
  DB_PASSWORD=dq4ytR4VB4tyFOTn \
  DB_PORT=5432 \
  DEBUG=False
git push heroku main
heroku run python manage.py migrate
heroku run python manage.py createsuperuser

# Visit: https://your-app-name.herokuapp.com
```

### 3. View Logs
```bash
heroku logs --tail
```

---

## 🐳 Docker Deployment (Alternative)

### Local Testing
```bash
docker-compose up --build
# Visit: http://localhost:8000
```

### Production with Docker
```bash
# For DigitalOcean, AWS, Google Cloud, etc.
docker build -t airbnb-clone .
docker run -d \
  -e DB_HOST=db.xviewcbkdtogorfyuawe.supabase.co \
  -e DB_NAME=postgres \
  -e DB_USER=postgres \
  -e DB_PASSWORD=dq4ytR4VB4tyFOTn \
  -e DB_PORT=5432 \
  -e DEBUG=False \
  -p 80:8000 \
  airbnb-clone
```

---

## 📋 Environment Variables Required

```env
DB_ENGINE=django.db.backends.postgresql
DB_NAME=postgres
DB_USER=postgres
DB_PASSWORD=dq4ytR4VB4tyFOTn
DB_HOST=db.xviewcbkdtogorfyuawe.supabase.co
DB_PORT=5432
DEBUG=False
SECRET_KEY=your-secret-key
ALLOWED_HOSTS=your-domain.com,www.your-domain.com
```

---

## ✅ Verification Checklist

Before deploying, run:
```bash
python verify_production.py
# Should show: ✅ ALL CHECKS PASSED
```

---

## 🔗 Important Files

| File | Purpose |
|------|---------|
| `.env` | Database credentials (NEVER commit) |
| `Procfile` | Heroku configuration |
| `Dockerfile` | Container image |
| `docker-compose.yml` | Local development |
| `requirements.txt` | Python dependencies |
| `DEPLOYMENT.md` | Detailed deployment guides |

---

## 🆘 Troubleshooting

### Static Files Not Working
```bash
python manage.py collectstatic --noinput
```

### Database Error
```bash
# Test connection
cd airbnb_clone
python manage.py dbshell
```

### Port Already in Use
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

---

## 📊 Deployment Platforms Comparison

| Platform | Cost | Time | Easy | Scaling |
|----------|------|------|------|---------|
| **Heroku** | $7/mo+ | 5 min | ⭐⭐⭐⭐⭐ | Good |
| **Railway** | Free tier | 3 min | ⭐⭐⭐⭐⭐ | Good |
| **Docker** | $5/mo+ | 15 min | ⭐⭐⭐⭐ | Excellent |
| **AWS EC2** | $5/mo+ | 30 min | ⭐⭐⭐ | Excellent |
| **DigitalOcean** | $4/mo+ | 10 min | ⭐⭐⭐⭐ | Excellent |

---

## 🎯 Recommended Path

1. **Easiest**: Railway.app (1 click deploy to GitHub)
2. **Most Popular**: Heroku (powerful free tier)
3. **Best Value**: DigitalOcean App Platform ($5/month)
4. **Most Control**: Docker + Your Server

---

## 🎊 You're Ready!

Your app is fully configured. Just pick a platform above and deploy!

Need detailed help? See: **DEPLOYMENT.md**

---

*Last updated: February 22, 2026*
