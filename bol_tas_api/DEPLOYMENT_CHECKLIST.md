# Render Deployment Checklist

## ✅ Pre-Deployment Checklist

### Code Preparation
- [ ] All code committed to Git
- [ ] Code pushed to GitHub
- [ ] `build.sh` is executable (chmod +x build.sh)
- [ ] `requirements.txt` includes all production dependencies
- [ ] `.env.example` created (don't commit `.env`)
- [ ] `.gitignore` configured properly

### Files Created
- [ ] `build.sh` - Build script
- [ ] `render.yaml` - Blueprint configuration
- [ ] `.env.example` - Environment variables template
- [ ] `RENDER_DEPLOYMENT.md` - Deployment guide
- [ ] Updated `requirements.txt` with production packages
- [ ] Updated `settings.py` for production

---

## 🚀 Deployment Steps

### Option A: Blueprint Deployment (Recommended)

- [ ] Push code to GitHub
- [ ] Go to Render Dashboard
- [ ] Click "New +" → "Blueprint"
- [ ] Connect GitHub repository
- [ ] Select repository
- [ ] Click "Apply"
- [ ] Set `DJANGO_SUPERUSER_PASSWORD` environment variable
- [ ] Wait for deployment to complete
- [ ] Create superuser in Shell
- [ ] Test API endpoints

### Option B: Manual Deployment

- [ ] Create PostgreSQL database on Render
- [ ] Copy Internal Database URL
- [ ] Create Web Service
- [ ] Configure build and start commands
- [ ] Add all environment variables
- [ ] Deploy
- [ ] Create superuser
- [ ] Test API

---

## 🔧 Environment Variables to Set

### Required Variables
- [ ] `SECRET_KEY` - Generate new secret key
- [ ] `DEBUG` - Set to `False`
- [ ] `ALLOWED_HOSTS` - Set to `.onrender.com`
- [ ] `DATABASE_URL` - PostgreSQL connection string
- [ ] `DJANGO_SUPERUSER_EMAIL` - Admin email
- [ ] `DJANGO_SUPERUSER_PASSWORD` - Admin password

### Optional Variables
- [ ] `PYTHON_VERSION` - Set to `3.11.0`
- [ ] Email settings (if using SMTP)

---

## ✅ Post-Deployment Verification

### Basic Tests
- [ ] API is accessible at `https://bol-tas-api.onrender.com/v1/`
- [ ] Admin panel loads at `/admin/`
- [ ] Can login to admin panel
- [ ] Static files load correctly (CSS in admin)
- [ ] No errors in logs

### API Endpoint Tests
- [ ] POST `/v1/auth/login/` - Login works
- [ ] GET `/v1/dashboard/summary/` - Dashboard returns data
- [ ] POST `/v1/teens/register/` - Can register teen
- [ ] POST `/v1/attendance/check-in/` - Can check-in
- [ ] GET `/v1/teens/search/` - Search works

### Database Tests
- [ ] Migrations completed successfully
- [ ] Can create records in admin
- [ ] Can query database
- [ ] Superuser exists

---

## 🔒 Security Checklist

- [ ] `DEBUG=False` in production
- [ ] `SECRET_KEY` is unique and secure
- [ ] HTTPS is enabled (automatic on Render)
- [ ] Secure cookies enabled
- [ ] CSRF protection enabled
- [ ] No sensitive data in logs
- [ ] `.env` file not committed to Git
- [ ] Strong admin password set

---

## 📊 Monitoring Setup

- [ ] Check logs for errors
- [ ] Monitor CPU/Memory usage
- [ ] Set up uptime monitoring (optional)
- [ ] Configure error notifications (optional)

---

## 🎯 Optional Enhancements

- [ ] Add custom domain
- [ ] Set up automated backups
- [ ] Configure email SMTP
- [ ] Add sample data
- [ ] Update Postman collection with production URL
- [ ] Set up CI/CD pipeline
- [ ] Configure media file storage (Cloudinary/S3)

---

## 🆘 Troubleshooting

### If Build Fails
1. Check build logs in Render
2. Verify `build.sh` is executable
3. Check `requirements.txt` for errors
4. Verify Python version

### If App Won't Start
1. Check start command: `gunicorn bol_tas_api.wsgi:application`
2. Verify all environment variables are set
3. Check for errors in logs
4. Run `python manage.py check --deploy` in Shell

### If Database Connection Fails
1. Verify `DATABASE_URL` is set correctly
2. Use Internal Database URL, not External
3. Check database is in same region
4. Verify database is running

### If Static Files Don't Load
1. Run `python manage.py collectstatic` in Shell
2. Check `STATIC_ROOT` and `STATIC_URL` settings
3. Verify WhiteNoise is in MIDDLEWARE
4. Check build logs for collectstatic errors

---

## 📝 Quick Commands Reference

### In Render Shell

```bash
# Check deployment
python manage.py check --deploy

# Create superuser
python manage.py createsuperuser

# Run migrations
python manage.py migrate

# Collect static files
python manage.py collectstatic

# Add sample data
python populate_sample_data.py

# Access Django shell
python manage.py shell

# View logs
# (Use Logs tab in Render Dashboard)
```

---

## 🎊 Success Criteria

Your deployment is successful when:

✅ API responds at production URL  
✅ Admin panel is accessible and styled correctly  
✅ Can login with superuser credentials  
✅ All API endpoints return expected responses  
✅ Database queries work  
✅ No errors in logs  
✅ Static files load properly  
✅ HTTPS is working  

---

## 📚 Resources

- **Deployment Guide:** See `RENDER_DEPLOYMENT.md`
- **Render Docs:** https://render.com/docs
- **Django Deployment:** https://docs.djangoproject.com/en/stable/howto/deployment/
- **API Documentation:** See `README.md`

---

## 🎉 Ready to Deploy!

Follow the steps above and your BOL-TAS API will be live on Render!

**Estimated Time:** 15-30 minutes for first deployment

**Good luck! 🚀**

