# Bread of Life Teens Attendance System (BOL-TAS) API

A comprehensive Django REST API for managing teen attendance at Bread of Life Church services.

## Features

- **Teen Registration & Recovery**: Self-service registration with QR code generation
- **Check-In System**: Multiple check-in methods (QR code, BOL-Key, manual search)
- **Dashboard Analytics**: Real-time metrics, trends, and reports
- **User Management**: Role-based access control (Admin/Usher)
- **Data Export**: Excel reports for board meetings
- **Shepherding Tools**: Automated tracking of absent members

## Technology Stack

- Django 6.0
- Django REST Framework 3.16
- JWT Authentication (Simple JWT)
- QR Code Generation
- Excel Export (openpyxl)
- SQLite Database (development)

## Installation

1. **Install Dependencies**
```bash
pip install -r requirements.txt
```

2. **Run Migrations**
```bash
python manage.py migrate
```

3. **Create Superuser** (Already created)
```bash
python create_superuser.py
```
- Email: `admin@breadoflife.org`
- Password: `admin123`

4. **Populate Sample Data** (Optional)
```bash
python populate_sample_data.py
```

5. **Run Development Server**

**Windows (Recommended):**
```bash
start_server.bat
```

**Or using Python:**
```bash
python manage.py runserver --noreload
```

**Note:** Use `--noreload` flag to prevent memory issues with file watching on Windows.

The API will be available at: `http://localhost:8000/v1/`

## API Endpoints

### Public Endpoints (No Authentication Required)

#### Register New Teen
```http
POST /v1/teens/register/
Content-Type: application/json

{
  "full_name": "John Doe",
  "email": "john.doe@example.com",
  "phone": "0241234567",
  "parent_name": "Mrs. Doe",
  "parent_phone": "0244567890",
  "area": "Dansoman",
  "education_level": "JHS"
}
```

#### Recover BOL-Key
```http
POST /v1/teens/recover/
Content-Type: application/json

{
  "email": "john.doe@example.com"
}
```

### Authentication

#### Login (Get JWT Token)
```http
POST /v1/auth/login/
Content-Type: application/json

{
  "email": "admin@breadoflife.org",
  "password": "admin123"
}
```

Response:
```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

#### Refresh Token
```http
POST /v1/auth/refresh/
Content-Type: application/json

{
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

### Usher/Admin Endpoints (Requires Authentication)

**Note**: Include JWT token in all requests:
```
Authorization: Bearer <access_token>
```

#### Check-In Teen
```http
POST /v1/attendance/check-in/
Authorization: Bearer <token>
Content-Type: application/json

{
  "identifier": "26-001",
  "method": "bol_key",
  "service_type": "Sunday Service"
}
```

#### Search Teens
```http
GET /v1/teens/search/?q=Kofi
Authorization: Bearer <token>
```

#### Get Teen Details
```http
GET /v1/teens/{teen_id}/
Authorization: Bearer <token>
```

### Admin Dashboard Endpoints (Admin Only)

#### Dashboard Summary
```http
GET /v1/dashboard/summary/
Authorization: Bearer <token>
```

#### Attendance Trends
```http
GET /v1/dashboard/trends/?weeks=8
Authorization: Bearer <token>
```

#### Area Distribution
```http
GET /v1/dashboard/distro/
Authorization: Bearer <token>
```

#### Missing Members (Shepherding List)
```http
GET /v1/dashboard/missing/
Authorization: Bearer <token>
```

#### Usher Audit Log
```http
GET /v1/dashboard/ushers/?days=30
Authorization: Bearer <token>
```

#### Demographics
```http
GET /v1/dashboard/demo/
Authorization: Bearer <token>
```

#### Export Excel Report
```http
GET /v1/reports/excel/
Authorization: Bearer <token>
```

#### Manage Ushers
```http
POST /v1/ushers/manage/
Authorization: Bearer <token>
Content-Type: application/json

{
  "action": "invite",
  "email": "newusher@breadoflife.org",
  "full_name": "New Usher",
  "role": "usher",
  "password": "securepassword123"
}
```

## Testing Credentials

### Admin Account
- Email: `admin@breadoflife.org`
- Password: `admin123`
- Role: Admin (Full access)

### Usher Accounts
- Email: `usher1@breadoflife.org` / Password: `usher123`
- Email: `usher2@breadoflife.org` / Password: `usher123`
- Role: Usher (Check-in and search only)

### Sample Teens
After running `populate_sample_data.py`, you'll have 10 sample teens with BOL-Keys: `26-001` to `26-010`

## Database Models

### Teen
- Unique BOL-Key (auto-generated: YY-XXX format)
- QR Code (auto-generated on registration)
- Personal info (name, email, phone)
- Parent info (name, phone)
- Demographics (area, education level)

### Usher
- Custom user model (email-based authentication)
- Roles: Admin or Usher
- JWT token authentication

### Attendance
- Links Teen + Usher + Service
- Tracks check-in method (QR, BOL-Key, Manual)
- Prevents duplicate check-ins per day/service
- Maintains audit trail

## Business Logic

### BOL-Key Generation
- Format: `YY-XXX` (e.g., `26-001` for 2026)
- Auto-increments per year
- Unique identifier for each teen

### QR Code
- Contains Teen UUID
- Generated automatically on registration
- Stored as image file in media folder

### Duplicate Name Handling
- Search results include "tie-breaker" info
- Shows area and masked parent phone
- Helps ushers identify correct teen

### Missing Members Logic
- Identifies teens absent for 3+ consecutive weeks
- Calculates weeks absent from last attendance
- Provides contact info for follow-up

### Check-In Validation
- Prevents duplicate check-ins (same teen, same day, same service)
- Supports multiple services per day
- Records usher who performed check-in

## Email Configuration

Currently configured for console output (development):
```python
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
```

For production, update settings.py with SMTP configuration:
```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-app-password'
```

## Admin Panel

Access Django admin at: `http://localhost:8000/admin/`

Features:
- Manage teens, ushers, and attendance records
- View QR codes
- Filter and search capabilities
- Bulk actions

## Project Structure

```
bol_tas_api/
├── bol_tas_api/          # Project settings
│   ├── settings.py       # Django configuration
│   ├── urls.py           # Main URL routing
│   └── wsgi.py           # WSGI config
├── tas_api/              # Main app
│   ├── models.py         # Data models
│   ├── serializers.py    # DRF serializers
│   ├── views.py          # API views
│   ├── urls.py           # App URL routing
│   ├── permissions.py    # Custom permissions
│   └── admin.py          # Admin configuration
├── media/                # Uploaded files (QR codes)
├── manage.py             # Django management
├── requirements.txt      # Python dependencies
└── README.md             # This file
```

## Response Codes

- `200 OK`: Request successful
- `201 Created`: Registration or check-in successful
- `400 Bad Request`: Validation error (e.g., already checked in)
- `401 Unauthorized`: Missing or expired token
- `403 Forbidden`: Insufficient permissions
- `404 Not Found`: Resource not found

## Development Notes

1. **Media Files**: QR codes are stored in `media/qr_codes/`
2. **Database**: SQLite for development (consider PostgreSQL for production)
3. **Timezone**: Set to UTC (adjust in settings.py if needed)
4. **Pagination**: Default 50 items per page
5. **JWT Tokens**: Access token valid for 8 hours, refresh for 7 days

## Future Enhancements

- [ ] SMS notifications for absent members
- [ ] Mobile app integration
- [ ] Real-time dashboard updates (WebSockets)
- [ ] Visitor tracking and follow-up
- [ ] Event-specific attendance tracking
- [ ] Parent portal for viewing attendance
- [ ] Automated weekly reports via email

## Support

For issues or questions, contact the development team.

---

**Built with ❤️ for Bread of Life Church**

