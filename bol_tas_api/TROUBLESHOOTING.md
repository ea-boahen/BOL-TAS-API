# BOL-TAS API Troubleshooting Guide

## Common Issues and Solutions

### 1. MemoryError when starting server

**Error:**
```
MemoryError
File "...\glob.py", line 485, in select_recursive_step
    with self.scandir(path) as scandir_it:
```

**Cause:** Django's auto-reloader tries to watch too many files, causing memory issues on Windows.

**Solution:** Use the `--noreload` flag when starting the server:

```bash
# Option 1: Use the batch file (easiest)
start_server.bat

# Option 2: Use Python directly
python manage.py runserver --noreload

# Option 3: Use the run script
python run_server.py
```

**Note:** With `--noreload`, you'll need to manually restart the server after making code changes.

---

### 2. Server won't start - Port already in use

**Error:**
```
Error: That port is already in use.
```

**Solution:**

**Windows:**
```bash
# Find process using port 8000
netstat -ano | findstr :8000

# Kill the process (replace PID with actual process ID)
taskkill /PID <PID> /F
```

**Alternative:** Use a different port:
```bash
python manage.py runserver 8080 --noreload
```

---

### 3. Import errors or module not found

**Error:**
```
ModuleNotFoundError: No module named 'rest_framework'
```

**Solution:** Reinstall dependencies:
```bash
pip install -r requirements.txt
```

---

### 4. Database errors

**Error:**
```
django.db.utils.OperationalError: no such table: tas_api_teen
```

**Solution:** Run migrations:
```bash
python manage.py migrate
```

If that doesn't work, reset the database:
```bash
# WARNING: This deletes all data!
del db.sqlite3
python manage.py migrate
python create_superuser.py
python populate_sample_data.py
```

---

### 5. Authentication errors (401 Unauthorized)

**Error:**
```
{"detail": "Authentication credentials were not provided."}
```

**Solution:** Make sure you're including the JWT token in the Authorization header:

```bash
# First, login to get token
curl -X POST http://localhost:8000/v1/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"email":"admin@breadoflife.org","password":"admin123"}'

# Then use the token
curl -X GET http://localhost:8000/v1/dashboard/summary/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN_HERE"
```

---

### 6. Permission denied (403 Forbidden)

**Error:**
```
{"detail": "You do not have permission to perform this action."}
```

**Cause:** You're trying to access an admin-only endpoint with a usher account.

**Solution:** Login with an admin account:
- Email: `admin@breadoflife.org`
- Password: `admin123`

---

### 7. QR codes not generating

**Issue:** QR code field is empty in admin panel.

**Solution:** QR codes are generated automatically when a teen is created. If missing:

1. Check that the `media/qr_codes/` directory exists
2. Ensure Pillow is installed: `pip install pillow`
3. Try re-saving the teen record in admin panel

---

### 8. Email not sending

**Issue:** Emails not being received.

**Explanation:** The system is configured to use console email backend for development.

**To see emails:** Check the terminal/console where the server is running. Emails will be printed there.

**For production:** Update `settings.py` with SMTP settings:
```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-app-password'
```

---

### 9. Static files not loading in admin panel

**Issue:** Admin panel looks broken (no CSS).

**Solution:** Collect static files:
```bash
python manage.py collectstatic --noinput
```

---

### 10. Can't login to admin panel

**Issue:** Invalid credentials.

**Solution:** Use the default admin credentials:
- Email: `admin@breadoflife.org`
- Password: `admin123`

If you forgot the password, create a new superuser:
```bash
python create_superuser.py
```

---

## Performance Tips

### 1. Reduce memory usage
- Always use `--noreload` flag on Windows
- Close unnecessary applications
- Increase virtual memory if needed

### 2. Speed up development
- Use `--noreload` to reduce CPU usage
- Use SQLite browser to inspect database directly
- Use Postman for API testing instead of browser

### 3. Database optimization
- For production, switch to PostgreSQL
- Add database indexes for frequently queried fields
- Use database connection pooling

---

## Getting Help

### Check logs
Server logs are displayed in the terminal where you ran the server.

### Verify installation
```bash
python manage.py check
```

### Test database connection
```bash
python manage.py dbshell
```

### Check Python version
```bash
python --version
# Should be Python 3.8 or higher
```

### Check installed packages
```bash
pip list
```

---

## Still Having Issues?

1. **Check the documentation:**
   - README.md - Full API documentation
   - QUICKSTART.md - Quick start guide
   - PROJECT_SUMMARY.md - Implementation details

2. **Verify your setup:**
   - Python 3.8+ installed
   - All dependencies installed (`pip install -r requirements.txt`)
   - Migrations applied (`python manage.py migrate`)
   - Server running (`python manage.py runserver --noreload`)

3. **Common fixes:**
   - Restart the server
   - Clear browser cache
   - Delete `__pycache__` folders
   - Reinstall dependencies

---

## Quick Reference

### Start Server (Windows)
```bash
start_server.bat
```

### Reset Everything
```bash
del db.sqlite3
python manage.py migrate
python create_superuser.py
python populate_sample_data.py
python manage.py runserver --noreload
```

### Test API
```bash
pip install requests
python test_api.py
```

---

**Last Updated:** January 2026

