# Testing BOL-TAS API with Postman

## Step-by-Step Guide

### Step 1: Install Postman

1. Download Postman from: https://www.postman.com/downloads/
2. Install and open Postman
3. Create a free account (optional but recommended)

---

### Step 2: Import the Collection

**Option A: Import the JSON file**

1. In Postman, click **"Import"** button (top left)
2. Click **"Upload Files"**
3. Navigate to your project folder: `bol_tas_api`
4. Select **`BOL-TAS-API.postman_collection.json`**
5. Click **"Import"**

**Option B: Manual setup** (if import doesn't work)
- See "Manual Setup" section below

---

### Step 3: Start Your Server

Before testing, make sure your server is running:

```bash
cd bol_tas_api
start_server.bat
```

Server should be running at: `http://localhost:8000`

---

### Step 4: Test the API

#### Test 1: Login (Get JWT Token)

1. In Postman, expand the **"BOL-TAS API"** collection
2. Expand **"Authentication"** folder
3. Click on **"Login (Admin)"**
4. Click **"Send"** button

**Expected Response:**
```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

**Note:** The collection is configured to automatically save the `access` token for use in other requests!

#### Test 2: Check Dashboard Summary (Admin Only)

1. Go to **"Admin Dashboard"** folder
2. Click **"Dashboard Summary"**
3. Click **"Send"**

**Expected Response:**
```json
{
  "total_members": 10,
  "present_today": 7,
  "attendance_percentage": 70.0,
  "growth_last_month": 10
}
```

#### Test 3: Register a New Teen (Public)

1. Go to **"Public Endpoints"** folder
2. Click **"Register Teen"**
3. Modify the request body if needed
4. Click **"Send"**

**Expected Response:**
```json
{
  "message": "Registration successful! Check your email for your BOL-Key and QR code.",
  "bol_key": "26-011",
  "teen_id": "uuid-here"
}
```

#### Test 4: Check-In a Teen

1. Go to **"Check-In"** folder
2. Click **"Check-In (BOL-Key)"**
3. Make sure you're logged in (token is set)
4. Click **"Send"**

**Expected Response:**
```json
{
  "message": "Kofi Mensah checked in successfully!",
  "teen": {
    "name": "Kofi Mensah",
    "bol_key": "26-001",
    "area": "Dansoman"
  },
  "check_in_time": "2026-01-04T21:30:00Z"
}
```

---

## Complete Collection Setup (Manual)

If you need to set up manually, here's how:

### 1. Create Collection Variables

1. Click on **"BOL-TAS API"** collection
2. Go to **"Variables"** tab
3. Add these variables:

| Variable | Initial Value | Current Value |
|----------|---------------|---------------|
| base_url | http://localhost:8000/v1 | http://localhost:8000/v1 |
| token | (leave empty) | (leave empty) |

### 2. Create Requests

#### A. Login Request

**Name:** Login (Admin)  
**Method:** POST  
**URL:** `{{base_url}}/auth/login/`  
**Headers:**
- Content-Type: `application/json`

**Body (raw JSON):**
```json
{
  "email": "admin@breadoflife.org",
  "password": "admin123"
}
```

**Tests (Scripts tab):**
```javascript
if (pm.response.code === 200) {
    var jsonData = pm.response.json();
    pm.collectionVariables.set('token', jsonData.access);
}
```

#### B. Dashboard Summary

**Name:** Dashboard Summary  
**Method:** GET  
**URL:** `{{base_url}}/dashboard/summary/`  
**Headers:**
- Authorization: `Bearer {{token}}`

#### C. Register Teen

**Name:** Register Teen  
**Method:** POST  
**URL:** `{{base_url}}/teens/register/`  
**Headers:**
- Content-Type: `application/json`

**Body (raw JSON):**
```json
{
  "full_name": "New Teen",
  "email": "newteen@example.com",
  "phone": "0241234567",
  "parent_name": "Parent Name",
  "parent_phone": "0244567890",
  "area": "Dansoman",
  "education_level": "JHS"
}
```

#### D. Check-In Teen

**Name:** Check-In (BOL-Key)  
**Method:** POST  
**URL:** `{{base_url}}/attendance/check-in/`  
**Headers:**
- Authorization: `Bearer {{token}}`
- Content-Type: `application/json`

**Body (raw JSON):**
```json
{
  "identifier": "26-001",
  "method": "bol_key",
  "service_type": "Sunday Service"
}
```

---

## All Available Endpoints for Testing

### Public Endpoints (No Token Required)

1. **POST** `{{base_url}}/teens/register/`
2. **POST** `{{base_url}}/teens/recover/`

### Authentication

3. **POST** `{{base_url}}/auth/login/`
4. **POST** `{{base_url}}/auth/refresh/`

### Usher/Admin Endpoints (Token Required)

5. **POST** `{{base_url}}/attendance/check-in/`
6. **GET** `{{base_url}}/teens/search/?q=Kofi`
7. **GET** `{{base_url}}/teens/{teen_id}/`

### Admin Dashboard (Admin Token Required)

8. **GET** `{{base_url}}/dashboard/summary/`
9. **GET** `{{base_url}}/dashboard/trends/?weeks=8`
10. **GET** `{{base_url}}/dashboard/distro/`
11. **GET** `{{base_url}}/dashboard/missing/`
12. **GET** `{{base_url}}/dashboard/ushers/?days=30`
13. **GET** `{{base_url}}/dashboard/demo/`

### Data Export & Management (Admin Token Required)

14. **GET** `{{base_url}}/reports/excel/`
15. **POST** `{{base_url}}/ushers/manage/`
16. **GET** `{{base_url}}/ushers/manage/`

---

## Tips for Testing

### 1. Always Login First
Before testing protected endpoints, run the **"Login (Admin)"** request to get a token.

### 2. Check Token is Set
After login, verify the token is saved:
1. Click on collection name
2. Go to "Variables" tab
3. Check that `token` has a value

### 3. Use Different Accounts

**Admin Account (Full Access):**
```json
{
  "email": "admin@breadoflife.org",
  "password": "admin123"
}
```

**Usher Account (Limited Access):**
```json
{
  "email": "usher1@breadoflife.org",
  "password": "usher123"
}
```

### 4. Test Error Cases

Try these to see error responses:
- Login with wrong password
- Access admin endpoint with usher token
- Check-in same teen twice
- Use invalid BOL-Key

---

## Common Issues

### Issue 1: "Could not get response"
**Solution:** Make sure server is running (`start_server.bat`)

### Issue 2: 401 Unauthorized
**Solution:** Run login request first to get token

### Issue 3: 403 Forbidden
**Solution:** You're using usher token for admin endpoint. Login as admin.

### Issue 4: Token expired
**Solution:** Run login request again to get new token

---

## Sample Test Workflow

Here's a complete testing workflow:

```
1. Login (Admin)
   ↓
2. Dashboard Summary (verify metrics)
   ↓
3. Search Teens (search for "Kofi")
   ↓
4. Check-In Teen (use BOL-Key: 26-001)
   ↓
5. Dashboard Summary (verify count increased)
   ↓
6. View Missing Members
   ↓
7. Export Excel Report
```

---

## Advanced: Environment Variables

For testing multiple environments (dev, staging, prod):

1. Click **"Environments"** (left sidebar)
2. Create **"Development"** environment
3. Add variables:
   - `base_url`: `http://localhost:8000/v1`
   - `admin_email`: `admin@breadoflife.org`
   - `admin_password`: `admin123`

4. Select environment from dropdown (top right)

---

## Next Steps

1. ✅ Import the collection
2. ✅ Start your server
3. ✅ Run "Login (Admin)"
4. ✅ Test all endpoints
5. ✅ Try different scenarios
6. ✅ Check error responses

**Happy Testing! 🚀**

