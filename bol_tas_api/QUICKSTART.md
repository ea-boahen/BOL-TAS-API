# BOL-TAS API Quick Start Guide

## 🚀 Get Started in 5 Minutes

### Step 1: Verify Installation
All dependencies are already installed. Verify with:
```bash
python manage.py check
```

### Step 2: Database is Ready
Migrations have been applied and sample data is loaded:
- ✅ 10 sample teens (BOL-Keys: 26-001 to 26-010)
- ✅ 3 users (1 admin, 2 ushers)
- ✅ 26 attendance records

### Step 3: Start the Server

**Option A: Using the batch file (Windows - Recommended)**
```bash
start_server.bat
```

**Option B: Using Python directly**
```bash
python manage.py runserver --noreload
```

**Option C: Using the run script**
```bash
python run_server.py
```

**Note:** We use `--noreload` to prevent memory issues with the file watcher on Windows.
You'll need to manually restart the server after making code changes.

The API will be available at: **http://localhost:8000/v1/**

### Step 4: Test the API

#### Option A: Using the Test Script
```bash
# In a new terminal (keep server running)
pip install requests
python test_api.py
```

#### Option B: Using cURL

**1. Login to get JWT token:**
```bash
curl -X POST http://localhost:8000/v1/auth/login/ \
  -H "Content-Type: application/json" \
  -d "{\"email\":\"admin@breadoflife.org\",\"password\":\"admin123\"}"
```

**2. Use the token for authenticated requests:**
```bash
# Replace YOUR_TOKEN with the access token from login
curl -X GET http://localhost:8000/v1/dashboard/summary/ \
  -H "Authorization: Bearer YOUR_TOKEN"
```

#### Option C: Using Postman
1. Import `BOL-TAS-API.postman_collection.json`
2. Run "Login (Admin)" request
3. Token will be automatically saved
4. Test other endpoints

### Step 5: Access Admin Panel
Visit: **http://localhost:8000/admin/**

Login with:
- Email: `admin@breadoflife.org`
- Password: `admin123`

## 📋 Quick Reference

### Test Accounts

| Role | Email | Password |
|------|-------|----------|
| Admin | admin@breadoflife.org | admin123 |
| Usher | usher1@breadoflife.org | usher123 |
| Usher | usher2@breadoflife.org | usher123 |

### Sample BOL-Keys
- `26-001` - Kofi Mensah
- `26-002` - Ama Serwaa
- `26-003` - Kwame Asante
- ... (26-004 to 26-010)

### Key Endpoints

| Endpoint | Method | Auth | Description |
|----------|--------|------|-------------|
| `/v1/auth/login/` | POST | No | Get JWT token |
| `/v1/teens/register/` | POST | No | Register new teen |
| `/v1/attendance/check-in/` | POST | Yes | Check-in teen |
| `/v1/teens/search/?q=name` | GET | Yes | Search teens |
| `/v1/dashboard/summary/` | GET | Admin | Dashboard metrics |
| `/v1/reports/excel/` | GET | Admin | Download Excel report |

## 🧪 Testing Scenarios

### Scenario 1: Register a New Teen
```bash
curl -X POST http://localhost:8000/v1/teens/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "full_name": "Jane Doe",
    "email": "jane.doe@example.com",
    "phone": "0241234567",
    "parent_name": "Mrs. Doe",
    "parent_phone": "0244567890",
    "area": "Dansoman",
    "education_level": "SHS"
  }'
```

### Scenario 2: Check-In a Teen
```bash
# First, login and get token
TOKEN=$(curl -s -X POST http://localhost:8000/v1/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"email":"usher1@breadoflife.org","password":"usher123"}' \
  | python -c "import sys, json; print(json.load(sys.stdin)['access'])")

# Then check-in
curl -X POST http://localhost:8000/v1/attendance/check-in/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "identifier": "26-001",
    "method": "bol_key",
    "service_type": "Sunday Service"
  }'
```

### Scenario 3: View Dashboard
```bash
# Get admin token
TOKEN=$(curl -s -X POST http://localhost:8000/v1/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"email":"admin@breadoflife.org","password":"admin123"}' \
  | python -c "import sys, json; print(json.load(sys.stdin)['access'])")

# View summary
curl -X GET http://localhost:8000/v1/dashboard/summary/ \
  -H "Authorization: Bearer $TOKEN"
```

## 🔧 Troubleshooting

### Server won't start
```bash
# Check for errors
python manage.py check

# Check if port 8000 is in use
netstat -ano | findstr :8000  # Windows
lsof -i :8000                 # Mac/Linux
```

### Database issues
```bash
# Reset database (WARNING: Deletes all data)
rm db.sqlite3
python manage.py migrate
python create_superuser.py
python populate_sample_data.py
```

### Import errors
```bash
# Reinstall dependencies
pip install -r requirements.txt
```

## 📚 Next Steps

1. Read the full [README.md](README.md) for detailed API documentation
2. Explore the Django admin panel
3. Test all endpoints using Postman collection
4. Review the code in `tas_api/` folder
5. Customize for your specific needs

## 🎯 Common Tasks

### Add a new usher
```bash
curl -X POST http://localhost:8000/v1/ushers/manage/ \
  -H "Authorization: Bearer $ADMIN_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "action": "invite",
    "email": "newusher@breadoflife.org",
    "full_name": "New Usher",
    "role": "usher",
    "password": "securepass123"
  }'
```

### Export attendance report
Visit in browser (while logged in as admin):
```
http://localhost:8000/v1/reports/excel/
```

Or use cURL:
```bash
curl -X GET http://localhost:8000/v1/reports/excel/ \
  -H "Authorization: Bearer $ADMIN_TOKEN" \
  -o report.xlsx
```

---

**Need help?** Check the [README.md](README.md) or review the API specification document.

