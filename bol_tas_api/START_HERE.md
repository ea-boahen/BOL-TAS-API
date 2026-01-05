# 🚀 BOL-TAS API - START HERE

## Welcome to the Bread of Life Teens Attendance System API!

This is a complete, production-ready Django REST API for managing teen attendance at church services.

---

## ⚡ Quick Start (3 Steps)

### Step 1: Start the Server

**Windows (Easiest):**
```bash
start_server.bat
```

**Or using command line:**
```bash
python manage.py runserver --noreload
```

**Important:** Always use `--noreload` flag to prevent memory issues on Windows.

### Step 2: Access the API

The server will start at:
- **API Base URL:** http://localhost:8000/v1/
- **Admin Panel:** http://localhost:8000/admin/
- **API Documentation:** See README.md

### Step 3: Test the API

**Option A: Use the admin panel**
1. Go to http://localhost:8000/admin/
2. Login with:
   - Email: `admin@breadoflife.org`
   - Password: `admin123`

**Option B: Test with cURL**
```bash
# Login to get token
curl -X POST http://localhost:8000/v1/auth/login/ -H "Content-Type: application/json" -d "{\"email\":\"admin@breadoflife.org\",\"password\":\"admin123\"}"

# Use the token to access dashboard
curl -X GET http://localhost:8000/v1/dashboard/summary/ -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

**Option C: Use Postman (Recommended for API testing)**
1. Download Postman: https://www.postman.com/downloads/
2. Import `BOL-TAS-API.postman_collection.json`
3. Click "Login (Admin)" and Send
4. Test other endpoints
5. See **POSTMAN_QUICK_START.md** for detailed guide

**Option D: Run automated tests**
```bash
pip install requests
python test_api.py
```

---

## 📚 Documentation

| File | Description |
|------|-------------|
| **POSTMAN_QUICK_START.md** | ⭐ Test API with Postman (5 min) |
| **RENDER_DEPLOYMENT.md** | 🚀 Deploy to Render (production) |
| **DEPLOYMENT_CHECKLIST.md** | Deployment checklist |
| **POSTMAN_GUIDE.md** | Complete Postman testing guide |
| **QUICKSTART.md** | 5-minute quick start guide |
| **README.md** | Complete API documentation |
| **TROUBLESHOOTING.md** | Common issues and solutions |
| **PROJECT_SUMMARY.md** | Implementation details |

---

## 🔑 Test Accounts

### Admin Account (Full Access)
- Email: `admin@breadoflife.org`
- Password: `admin123`

### Usher Accounts (Check-in Only)
- Email: `usher1@breadoflife.org` / Password: `usher123`
- Email: `usher2@breadoflife.org` / Password: `usher123`

### Sample Teens
- BOL-Keys: `26-001` to `26-010`
- 10 teens with full profiles and QR codes
- 26 attendance records across 4 weeks

---

## 🎯 What Can You Do?

### Public Endpoints (No Login Required)
✅ Register new teens  
✅ Recover BOL-Key via email  

### Usher Endpoints (Login Required)
✅ Check-in teens (QR code, BOL-Key, or manual search)  
✅ Search for teens by name  
✅ View teen profiles and attendance history  

### Admin Dashboard (Admin Only)
✅ View attendance summary and metrics  
✅ See attendance trends (charts)  
✅ View area distribution  
✅ Get shepherding list (absent members)  
✅ View usher audit log  
✅ See demographics breakdown  
✅ Export Excel reports  
✅ Manage ushers (invite/deactivate)  

---

## 🛠️ Common Commands

### Start Server
```bash
start_server.bat
# or
python manage.py runserver --noreload
```

### Access Admin Panel
```
http://localhost:8000/admin/
```

### Run Tests
```bash
python test_api.py
```

### Reset Database (if needed)
```bash
del db.sqlite3
python manage.py migrate
python create_superuser.py
python populate_sample_data.py
```

---

## ⚠️ Important Notes

### Memory Error Fix
If you see a `MemoryError` when starting the server, **always use the `--noreload` flag**:
```bash
python manage.py runserver --noreload
```

This is a known issue with Django's file watcher on Windows. The `--noreload` flag disables auto-reload, so you'll need to manually restart the server after making code changes.

### Email Configuration
Emails are currently printed to the console (development mode). For production, configure SMTP settings in `settings.py`.

### Database
Currently using SQLite for development. For production, switch to PostgreSQL.

---

## 📊 System Overview

### Technology Stack
- Django 6.0
- Django REST Framework 3.16
- JWT Authentication
- QR Code Generation
- Excel Export

### Features
- 15 API endpoints
- 3 database models
- Role-based access control
- Auto BOL-Key generation (YY-XXX format)
- Auto QR code generation
- Duplicate check-in prevention
- Missing members tracking
- Excel report generation

---

## 🆘 Need Help?

1. **Server won't start?** → See TROUBLESHOOTING.md
2. **API not working?** → Check README.md for endpoint details
3. **Memory error?** → Use `--noreload` flag
4. **Can't login?** → Use credentials above
5. **Other issues?** → Check TROUBLESHOOTING.md

---

## 📁 Project Structure

```
bol_tas_api/
├── start_server.bat          ← Start here (Windows)
├── START_HERE.md             ← This file
├── QUICKSTART.md             ← Quick start guide
├── README.md                 ← Full documentation
├── TROUBLESHOOTING.md        ← Problem solving
├── manage.py                 ← Django management
├── requirements.txt          ← Dependencies
├── test_api.py              ← API tests
├── create_superuser.py      ← Create admin
├── populate_sample_data.py  ← Sample data
├── bol_tas_api/             ← Project settings
│   ├── settings.py          ← Configuration
│   └── urls.py              ← URL routing
└── tas_api/                 ← Main app
    ├── models.py            ← Data models
    ├── views.py             ← API endpoints
    ├── serializers.py       ← Data serializers
    └── admin.py             ← Admin config
```

---

## ✅ System Status

- ✅ Database created and migrated
- ✅ Admin account created
- ✅ Sample data loaded (10 teens, 26 attendance records)
- ✅ QR codes generated
- ✅ All 15 API endpoints implemented
- ✅ Documentation complete
- ✅ Ready to use!

---

## 🎊 You're All Set!

The BOL-TAS API is fully functional and ready to use. Start the server and begin testing!

```bash
start_server.bat
```

Then visit: **http://localhost:8000/admin/**

**Happy coding! 🚀**

