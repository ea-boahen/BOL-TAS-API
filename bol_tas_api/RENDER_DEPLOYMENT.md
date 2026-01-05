# Deploying BOL-TAS API to Render

## 🚀 Complete Deployment Guide

This guide will walk you through deploying the BOL-TAS API to Render's free tier.

---

## 📋 Prerequisites

- ✅ Render account (free): https://render.com/
- ✅ GitHub account (to host your code)
- ✅ Your code pushed to a GitHub repository

---

## 🎯 Deployment Options

### Option 1: Automatic Deployment (Recommended - Using Blueprint)
### Option 2: Manual Deployment (Step-by-Step)

---

## 🔵 Option 1: Automatic Deployment with Blueprint

This is the easiest method - Render will automatically set up everything!

### Step 1: Push Code to GitHub

```bash
# Initialize git (if not already done)
git init

# Add all files
git add .

# Commit
git commit -m "Prepare for Render deployment"

# Add remote (replace with your repo URL)
git remote add origin https://github.com/yourusername/bol-tas-api.git

# Push to GitHub
git push -u origin main
```

### Step 2: Deploy to Render

1. Go to: **https://render.com/dashboard**
2. Click **"New +"** → **"Blueprint"**
3. Connect your GitHub repository
4. Select the repository containing your code
5. Render will detect `render.yaml` and show:
   - Web Service: `bol-tas-api`
   - Database: `bol-tas-db`
6. Click **"Apply"**

### Step 3: Set Environment Variables

After deployment starts, go to your web service:

1. Click on **"bol-tas-api"** service
2. Go to **"Environment"** tab
3. Add this variable:
   - **Key:** `DJANGO_SUPERUSER_PASSWORD`
   - **Value:** Your secure admin password (e.g., `SecurePass123!`)

### Step 4: Wait for Deployment

- Initial deployment takes 5-10 minutes
- Watch the logs for progress
- Look for: `Build completed successfully!`

### Step 5: Create Superuser

After deployment, run this command in Render Shell:

1. Go to your service → **"Shell"** tab
2. Run:
```bash
python manage.py createsuperuser --noinput --email admin@breadoflife.org
```

### Step 6: Access Your API

Your API will be available at:
- **API URL:** `https://bol-tas-api.onrender.com/v1/`
- **Admin Panel:** `https://bol-tas-api.onrender.com/admin/`

---

## 🟢 Option 2: Manual Deployment

If you prefer manual setup or the blueprint doesn't work:

### Step 1: Create PostgreSQL Database

1. In Render Dashboard, click **"New +"**
2. Select **"PostgreSQL"**
3. Configure:
   - **Name:** `bol-tas-db`
   - **Database:** `bol_tas_db`
   - **User:** `bol_tas_user`
   - **Region:** Oregon (or closest to you)
   - **Plan:** Free
4. Click **"Create Database"**
5. **Copy the Internal Database URL** (you'll need this)

### Step 2: Create Web Service

1. Click **"New +"** → **"Web Service"**
2. Connect your GitHub repository
3. Configure:
   - **Name:** `bol-tas-api`
   - **Region:** Oregon (same as database)
   - **Branch:** `main`
   - **Root Directory:** `bol_tas_api` (if your code is in a subdirectory)
   - **Environment:** Python 3
   - **Build Command:** `./build.sh`
   - **Start Command:** `gunicorn bol_tas_api.wsgi:application`
   - **Plan:** Free

### Step 3: Add Environment Variables

In the **Environment** section, add these variables:

| Key | Value |
|-----|-------|
| `PYTHON_VERSION` | `3.11.0` |
| `DEBUG` | `False` |
| `SECRET_KEY` | Click "Generate" or use your own |
| `ALLOWED_HOSTS` | `.onrender.com` |
| `DATABASE_URL` | Paste the Internal Database URL from Step 1 |
| `DJANGO_SUPERUSER_EMAIL` | `admin@breadoflife.org` |
| `DJANGO_SUPERUSER_PASSWORD` | Your secure password |

### Step 4: Deploy

1. Click **"Create Web Service"**
2. Render will start building your app
3. Monitor the logs for any errors

### Step 5: Create Superuser

After successful deployment:

1. Go to your service → **"Shell"** tab
2. Run:
```bash
python manage.py createsuperuser --noinput --email $DJANGO_SUPERUSER_EMAIL
```

Or create manually:
```bash
python create_superuser.py
```

---

## 🎯 Post-Deployment Steps

### 1. Test Your API

```bash
# Test login
curl -X POST https://bol-tas-api.onrender.com/v1/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"email":"admin@breadoflife.org","password":"your-password"}'

# Test dashboard (use token from login)
curl -X GET https://bol-tas-api.onrender.com/v1/dashboard/summary/ \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

### 2. Access Admin Panel

1. Go to: `https://bol-tas-api.onrender.com/admin/`
2. Login with:
   - Email: `admin@breadoflife.org`
   - Password: (the one you set)

### 3. Add Sample Data (Optional)

In Render Shell:
```bash
python populate_sample_data.py
```

### 4. Update Postman Collection

Update your Postman base URL:
- Change from: `http://localhost:8000/v1`
- Change to: `https://bol-tas-api.onrender.com/v1`

---

## ⚙️ Configuration Details

### Files Created for Render

1. **`build.sh`** - Build script that runs on deployment
2. **`render.yaml`** - Blueprint configuration (automatic setup)
3. **`.env.example`** - Example environment variables
4. **Updated `requirements.txt`** - Added production dependencies
5. **Updated `settings.py`** - Production-ready configuration

### What Happens During Build

```bash
1. Install dependencies (pip install -r requirements.txt)
2. Collect static files (python manage.py collectstatic)
3. Run database migrations (python manage.py migrate)
4. Start gunicorn server
```

---

## 🔒 Security Features Enabled

When `DEBUG=False`, the following security features are automatically enabled:

- ✅ HTTPS redirect
- ✅ Secure cookies
- ✅ CSRF protection
- ✅ XSS protection
- ✅ Content type sniffing protection
- ✅ HSTS (HTTP Strict Transport Security)
- ✅ Clickjacking protection

---

## 📊 Monitoring Your App

### View Logs

1. Go to your service in Render Dashboard
2. Click **"Logs"** tab
3. See real-time application logs

### Check Metrics

1. Click **"Metrics"** tab
2. View:
   - CPU usage
   - Memory usage
   - Request count
   - Response times

---

## 🆓 Free Tier Limitations

### Web Service (Free)
- ✅ 750 hours/month (enough for 1 app running 24/7)
- ⚠️ Spins down after 15 minutes of inactivity
- ⚠️ First request after sleep takes ~30 seconds
- ✅ 512 MB RAM
- ✅ Shared CPU

### PostgreSQL (Free)
- ✅ 1 GB storage
- ✅ Expires after 90 days (can be extended)
- ⚠️ Limited connections

### Workarounds for Sleep Issue

**Option 1:** Use a cron job to ping your app every 14 minutes
**Option 2:** Upgrade to paid plan ($7/month - no sleep)
**Option 3:** Accept the 30-second wake-up time

---

## 🔧 Troubleshooting

### Build Failed

**Check build logs for errors:**
- Missing dependencies? Update `requirements.txt`
- Python version issue? Set `PYTHON_VERSION=3.11.0`
- Permission denied on `build.sh`? Make it executable locally first

### Database Connection Error

**Check:**
- Is `DATABASE_URL` set correctly?
- Is the database in the same region as web service?
- Copy the **Internal Database URL**, not External

### Static Files Not Loading

**Solution:**
```bash
# In Render Shell
python manage.py collectstatic --no-input
```

### 500 Internal Server Error

**Check logs:**
1. Go to service → Logs tab
2. Look for Python errors
3. Common issues:
   - Missing environment variables
   - Database not migrated
   - SECRET_KEY not set

---

## 🔄 Updating Your Deployment

### Automatic Updates

Render automatically redeploys when you push to GitHub:

```bash
git add .
git commit -m "Update feature"
git push origin main
```

Render will:
1. Detect the push
2. Run build.sh
3. Deploy new version
4. Zero-downtime deployment

### Manual Deploy

In Render Dashboard:
1. Go to your service
2. Click **"Manual Deploy"**
3. Select branch
4. Click **"Deploy"**

---

## 📱 Custom Domain (Optional)

### Add Your Own Domain

1. Go to service → **Settings**
2. Scroll to **Custom Domain**
3. Click **"Add Custom Domain"**
4. Enter your domain (e.g., `api.breadoflife.org`)
5. Update DNS records as instructed
6. Update `ALLOWED_HOSTS` environment variable

---

## 💾 Database Backups

### Manual Backup

```bash
# In Render Shell
pg_dump $DATABASE_URL > backup.sql
```

### Automated Backups

- Free tier: No automated backups
- Paid tier: Daily automated backups

---

## 🎊 Success Checklist

After deployment, verify:

- [ ] API is accessible at `https://bol-tas-api.onrender.com/v1/`
- [ ] Admin panel works at `/admin/`
- [ ] Can login with superuser credentials
- [ ] Dashboard endpoints return data
- [ ] Static files load correctly (admin CSS)
- [ ] Database migrations completed
- [ ] Environment variables are set
- [ ] Logs show no errors

---

## 📚 Additional Resources

- **Render Docs:** https://render.com/docs
- **Django Deployment:** https://docs.djangoproject.com/en/stable/howto/deployment/
- **Render Community:** https://community.render.com/

---

## 🆘 Need Help?

### Common Commands in Render Shell

```bash
# Check Python version
python --version

# Check installed packages
pip list

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Collect static files
python manage.py collectstatic

# Check Django configuration
python manage.py check --deploy

# Access Django shell
python manage.py shell

# View database tables
python manage.py dbshell
```

---

## 🎉 You're Live!

Your BOL-TAS API is now deployed and accessible worldwide!

**Next Steps:**
1. Test all endpoints with Postman
2. Add sample data
3. Share API URL with your team
4. Monitor logs for any issues
5. Consider upgrading for production use

**Your API URL:** `https://bol-tas-api.onrender.com/v1/`

**Happy Deploying! 🚀**

