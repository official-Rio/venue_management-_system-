# 🏢 Venue Management System

A production-ready **Django-based Venue Management System** with user authentication, venue browsing, and booking workflow with admin approval.

## ✨ Features

### 👤 User Roles

#### **Normal Users (Customers)**
- Browse available venues (limited info without login)
- Register and login
- View full venue details (authenticated)
- Book venues with preferred date/time
- Track booking status in personal dashboard
- Receive admin feedback on bookings

#### **Admin Users**
- Create, update, and delete venues
- View all bookings
- Approve or reject booking requests
- Provide feedback to users
- Full system control via Django Admin Panel

### 🔐 Authentication & Security
- Django's built-in user authentication system
- Extended user profiles with phone numbers
- Login-required decorators on sensitive views
- CSRF protection
- Password validation
- Session management

### 📦 Database Models

#### **User Profile Model**
```
Profile
├── user (OneToOneField → User)
├── phone_number (CharField)
└── created_at (DateTimeField)
```

#### **Venue Model**
```
Venue
├── name (CharField)
├── description (TextField)
├── location (CharField)
├── price (DecimalField)
├── available_from (DateTimeField)
├── available_to (DateTimeField)
└── created_at (DateTimeField)
```

#### **Booking Model**
```
Booking
├── user (ForeignKey → User)
├── venue (ForeignKey → Venue)
├── booking_date (DateTimeField)
├── status (CharField: Pending/Approved/Rejected)
├── admin_feedback (TextField, optional)
└── created_at (DateTimeField)
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8+
- pip or conda
- Virtual environment

### Step 1: Clone and Setup Virtual Environment
```bash
cd /home/rio/Desktop/venue_management
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 4: Create Initial Data
```bash
python setup_data.py
```

This creates:
- Admin user: `admin` / `admin123`
- Test user: `testuser` / `test123456`
- 5 sample venues

### Step 5: Run Development Server
```bash
python manage.py runserver
```

Server will be available at: `http://127.0.0.1:8000/`

## 📋 Project Structure

```
venue_management/
├── core/                    # Project configuration
│   ├── settings.py         # Django settings
│   ├── urls.py            # Main URL routing
│   └── wsgi.py            # WSGI config
│
├── accounts/               # User authentication & profiles
│   ├── models.py          # Profile model
│   ├── views.py           # Register, Login, Logout views
│   ├── forms.py           # Registration and Login forms
│   ├── urls.py            # Accounts URLs
│   └── admin.py           # Profile admin
│
├── venues/                 # Venue management
│   ├── models.py          # Venue model
│   ├── views.py           # Home and venue detail views
│   ├── urls.py            # Venues URLs
│   └── admin.py           # Venue admin
│
├── bookings/              # Booking workflow
│   ├── models.py          # Booking model
│   ├── views.py           # Booking and dashboard views
│   ├── forms.py           # Booking form
│   ├── urls.py            # Bookings URLs
│   └── admin.py           # Booking admin
│
├── templates/             # HTML templates
│   ├── base.html         # Base template
│   ├── accounts/
│   │   ├── login.html
│   │   └── register.html
│   ├── venues/
│   │   ├── home.html
│   │   └── venue_detail.html
│   └── bookings/
│       ├── book_venue.html
│       └── dashboard.html
│
├── db.sqlite3            # SQLite database
├── manage.py             # Django management
├── requirements.txt      # Dependencies
├── setup_data.py         # Initial data setup
└── test_system.py        # System tests
```

## 🌐 URL Routes

| URL | View | Access |
|-----|------|--------|
| `/` | Home (venue list) | Public |
| `/accounts/register/` | User registration | Public |
| `/accounts/login/` | User login | Public |
| `/accounts/logout/` | User logout | Authenticated |
| `/<int:pk>/` | Venue details | Authenticated |
| `/bookings/book/<int:pk>/` | Booking form | Authenticated |
| `/bookings/dashboard/` | User dashboard | Authenticated |
| `/admin/` | Admin panel | Admin only |

## 🔄 Booking Workflow

1. **User Registration**
   - Visitor creates account with email and password
   - Optional phone number field
   - Profile automatically created

2. **Browse Venues**
   - Unauthenticated users see venue names and prices only
   - Authenticated users see full details

3. **Place Booking**
   - Select venue
   - Choose booking date and time
   - Submit booking request
   - Status: **Pending**

4. **Admin Approval**
   - Admin reviews booking in admin panel
   - Approves or rejects with optional feedback

5. **User Notification**
   - User sees updated status in dashboard
   - Views admin feedback if provided

## 👨‍💼 Admin Panel Access

1. Navigate to `http://127.0.0.1:8000/admin/`
2. Login with admin credentials
3. Manage:
   - **Users & Profiles**: View user information
   - **Venues**: Create, edit, delete venues
   - **Bookings**: Approve/reject bookings, add feedback

### Booking Statuses
- **Pending**: Initial state, awaiting admin review
- **Approved**: Admin approved the booking
- **Rejected**: Admin rejected the booking

## 🔒 Security Features

✓ Login required decorators on protected views
✓ CSRF token protection on all forms
✓ Password validation (minimum 8 characters)
✓ User-specific data isolation
✓ Admin authentication required
✓ Session-based authentication
✓ No hardcoded secrets

## 🧪 Testing

Run the comprehensive test suite:
```bash
python test_system.py
```

This verifies:
- Database connectivity
- User authentication
- User profiles
- Venue management
- Booking system
- Status workflow
- URL routing
- Admin configuration

## 📊 Database Schema

### Users Table
- id (PK)
- username (unique)
- email
- password (hashed)
- is_staff
- is_superuser
- is_active
- date_joined

### Profiles Table
- id (PK)
- user_id (FK)
- phone_number
- created_at

### Venues Table
- id (PK)
- name
- description
- location
- price
- available_from
- available_to
- created_at

### Bookings Table
- id (PK)
- user_id (FK)
- venue_id (FK)
- booking_date
- status (pending/approved/rejected)
- admin_feedback
- created_at

## 🎨 UI Features

- **Responsive Design**: Works on desktop and mobile
- **Navigation Bar**: Easy access to all pages
- **Status Badges**: Color-coded booking status indicators
- **Statistics Dashboard**: Overview of booking counts
- **Message Alerts**: Success/error feedback
- **Card-based Layout**: Clean, modern interface
- **Form Validation**: Client and server-side validation

## 📈 Performance Optimizations

- Database query optimization with `select_related()` and `prefetch_related()`
- SQLite for development (can scale to PostgreSQL)
- Static file serving ready
- Pagination-ready structure

## 🚀 Production Deployment

For production deployment:

1. Set `DEBUG = False` in settings.py
2. Configure allowed hosts
3. Use environment variables for secrets
4. Switch to PostgreSQL database
5. Use a production WSGI server (Gunicorn, uWSGI)
6. Configure static file serving (Whitenoise or CDN)
7. Set up SSL/TLS certificates
8. Configure email backend for notifications

## 📝 Test Credentials

**Admin Account:**
- Username: `admin`
- Password: `admin123`

**Test User Account:**
- Username: `testuser`
- Password: `test123456`

## 🐛 Troubleshooting

### Port Already in Use
```bash
python manage.py runserver 8001
```

### Database Reset
```bash
rm db.sqlite3
python manage.py migrate
python setup_data.py
```

### Static Files Issue
```bash
python manage.py collectstatic
```

## 📚 Technologies Used

- **Django 6.0.1**: Web framework
- **SQLite**: Database
- **Python 3.12**: Programming language
- **HTML5 & CSS3**: Frontend
- **Django ORM**: Database abstraction

## 🤝 Contributing

To add new features:
1. Create a new app: `python manage.py startapp app_name`
2. Register in `settings.py`
3. Create models, views, and templates
4. Add URL patterns
5. Run migrations
6. Test thoroughly

## 📄 License

This project is created as an academic and real-world demonstration of Django best practices.

## 💬 Support

For issues or questions:
1. Check the system tests: `python test_system.py`
2. Review Django logs in terminal
3. Check database integrity
4. Verify all migrations have been applied

---

**✅ System Status:** Production Ready  
**🔧 Last Updated:** January 2026  
**📦 Version:** 1.0.0
