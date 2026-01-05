# Postman Quick Start - 5 Minutes

## 🚀 Get Started with Postman in 5 Steps

### Step 1: Download & Install Postman (2 minutes)

1. Go to: **https://www.postman.com/downloads/**
2. Download for Windows
3. Install and open Postman
4. Skip sign-in (or create free account)

---

### Step 2: Import the Collection (30 seconds)

1. In Postman, click **"Import"** button (top left corner)
2. Click **"Upload Files"** or drag and drop
3. Select file: **`BOL-TAS-API.postman_collection.json`**
   - Location: `C:\Users\Admin\Documents\BOL-TAS-API\bol_tas_api\`
4. Click **"Import"**
5. You should see **"BOL-TAS API"** in the left sidebar

---

### Step 3: Start Your Server (30 seconds)

Open Command Prompt or PowerShell:

```bash
cd C:\Users\Admin\Documents\BOL-TAS-API\bol_tas_api
start_server.bat
```

Wait for: `Starting development server at http://127.0.0.1:8000/`

---

### Step 4: Test Login (30 seconds)

1. In Postman left sidebar, expand **"BOL-TAS API"**
2. Expand **"Authentication"** folder
3. Click **"Login (Admin)"**
4. Click the blue **"Send"** button (top right)

**✅ Success Response:**
```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

**🎉 The token is automatically saved!** You can now use other endpoints.

---

### Step 5: Test Dashboard (30 seconds)

1. Expand **"Admin Dashboard"** folder
2. Click **"Dashboard Summary"**
3. Click **"Send"**

**✅ Success Response:**
```json
{
  "total_members": 10,
  "present_today": 7,
  "attendance_percentage": 70.0,
  "growth_last_month": 10
}
```

---

## 🎯 What's in the Collection?

### 📁 Authentication (2 requests)
- ✅ Login (Admin) - Get admin token
- ✅ Login (Usher) - Get usher token

### 📁 Public Endpoints (2 requests)
- ✅ Register Teen - Create new teen
- ✅ Recover BOL-Key - Resend BOL-Key to email

### 📁 Check-In & Search (2 requests)
- ✅ Check-In (BOL-Key) - Check-in a teen
- ✅ Search Teens - Search by name

### 📁 Admin Dashboard (6 requests)
- ✅ Dashboard Summary - Key metrics
- ✅ Dashboard Trends - Weekly trends
- ✅ Area Distribution - Pie chart data
- ✅ Missing Members - Shepherding list
- ✅ Usher Audit Log - Check-in audit
- ✅ Demographics - Education breakdown

### 📁 Management (2 requests)
- ✅ List Ushers - View all ushers
- ✅ Invite Usher - Create new usher

**Total: 14 ready-to-use requests!**

---

## 📝 Quick Test Workflow

Try this complete workflow:

```
1. Login (Admin)
   ↓ (token saved automatically)
2. Dashboard Summary
   ↓ (see current stats)
3. Search Teens (search "Kofi")
   ↓ (find teen)
4. Check-In (BOL-Key: 26-001)
   ↓ (check-in teen)
5. Dashboard Summary
   ↓ (verify count increased)
6. Missing Members
   ↓ (see who's absent)
```

---

## 🔧 How to Modify Requests

### Change Search Query
1. Click **"Search Teens"**
2. Look at URL: `{{base_url}}/teens/search/?q=Kofi`
3. Change `Kofi` to any name
4. Click **"Send"**

### Change BOL-Key for Check-In
1. Click **"Check-In (BOL-Key)"**
2. Go to **"Body"** tab
3. Change `"identifier": "26-001"` to another BOL-Key
4. Available: `26-001` to `26-010`
5. Click **"Send"**

### Register Different Teen
1. Click **"Register Teen"**
2. Go to **"Body"** tab
3. Modify the JSON:
```json
{
  "full_name": "Your Name Here",
  "email": "youremail@example.com",
  "phone": "0241234567",
  "parent_name": "Parent Name",
  "parent_phone": "0244567890",
  "area": "Dansoman",
  "education_level": "JHS"
}
```
4. Click **"Send"**

---

## 🎨 Understanding the Interface

### Left Sidebar
- **Collections** - Your imported API collection
- **Environments** - Different server configurations

### Main Panel
- **Request URL** - The endpoint you're calling
- **Params** - Query parameters (e.g., ?q=Kofi)
- **Authorization** - Auth settings (auto-configured)
- **Headers** - HTTP headers (auto-configured)
- **Body** - Request data (for POST requests)

### Bottom Panel
- **Response Body** - API response data
- **Status** - HTTP status code (200, 201, 401, etc.)
- **Time** - Request duration
- **Size** - Response size

---

## 🔑 Test Accounts

### Admin (Full Access)
```
Email: admin@breadoflife.org
Password: admin123
```

### Usher (Limited Access)
```
Email: usher1@breadoflife.org
Password: usher123
```

### Sample BOL-Keys
```
26-001 - Kofi Mensah
26-002 - Ama Serwaa
26-003 - Kwame Asante
... (26-004 to 26-010)
```

---

## ⚠️ Common Issues

### ❌ "Could not get response"
**Problem:** Server not running  
**Solution:** Run `start_server.bat`

### ❌ 401 Unauthorized
**Problem:** No token or expired token  
**Solution:** Run "Login (Admin)" request first

### ❌ 403 Forbidden
**Problem:** Using usher token for admin endpoint  
**Solution:** Login as admin

### ❌ 400 Bad Request - Already checked in
**Problem:** Teen already checked in today  
**Solution:** This is correct! Try different BOL-Key or wait until tomorrow

---

## 💡 Pro Tips

### Tip 1: Save Responses
Right-click on response → **"Save Response"** → Save as example

### Tip 2: Use Variables
The collection uses variables:
- `{{base_url}}` = `http://localhost:8000/v1`
- `{{token}}` = Auto-saved after login

### Tip 3: Organize Tests
Create folders for different test scenarios

### Tip 4: Use Environments
Create environments for dev/staging/prod:
1. Click **"Environments"** (left sidebar)
2. Click **"+"** to create new
3. Add `base_url` variable
4. Switch between environments

---

## 📚 Next Steps

1. ✅ Test all endpoints in the collection
2. ✅ Try different scenarios (errors, edge cases)
3. ✅ Modify requests to test your own data
4. ✅ Read full guide: **POSTMAN_GUIDE.md**
5. ✅ Check API docs: **README.md**

---

## 🎊 You're Ready!

You now have a complete Postman collection with 14 pre-configured requests. Start testing!

**Quick Start:**
1. Import collection ✅
2. Start server ✅
3. Login ✅
4. Test endpoints ✅

**Happy Testing! 🚀**

---

## Need More Help?

- **Full Postman Guide:** See `POSTMAN_GUIDE.md`
- **API Documentation:** See `README.md`
- **Troubleshooting:** See `TROUBLESHOOTING.md`
- **Quick Start:** See `QUICKSTART.md`

