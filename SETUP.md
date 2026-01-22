# 🚀 QUICK START GUIDE

## Complete Setup Instructions

### Step 1: Navigate to Project Directory
```bash
cd d:\DJANGO\Unit1
```

### Step 2: Create Virtual Environment (Recommended)
```bash
python -m venv venv
venv\Scripts\activate
```

### Step 3: Install Dependencies
```bash
pip install django pillow
```

### Step 4: Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 5: Populate Initial Data
```bash
python manage.py populate_data
```

**This creates:**
- ✅ Admin account: `admin` / `test@1234`
- ✅ Test Patient: `patient1` / `test@1234`
- ✅ Test Doctor: `doctor1` / `test@1234`
- ✅ 10 diseases with full information
- ✅ 7 water sources

### Step 6: Start Development Server
```bash
python manage.py runserver
```

### Step 7: Access the Application
Open browser and go to: **http://127.0.0.1:8000/**

---

## 🔑 Test Accounts

### Admin Portal
- **URL**: http://127.0.0.1:8000/admin/dashboard/
- **Username**: `admin`
- **Password**: `test@1234`

### Doctor Portal
- **URL**: http://127.0.0.1:8000/doctor/dashboard/
- **Username**: `doctor1`
- **Password**: `test@1234`

### Patient Portal
- **URL**: http://127.0.0.1:8000/patient/dashboard/
- **Username**: `patient1`
- **Password**: `test@1234`

---

## 📋 Features to Explore

### Patient Features
1. ✅ Complete health profile
2. ✅ Take symptom assessment
3. ✅ View assessment results with risk levels
4. ✅ Request doctor consultation
5. ✅ Track consultation status
6. ✅ View all past assessments

### Doctor Features
1. ✅ View pending consultations
2. ✅ Review patient assessments
3. ✅ Provide medical diagnosis
4. ✅ Write prescriptions
5. ✅ Add clinical notes
6. ✅ Update consultation status
7. ✅ View patient list

### Admin Features
1. ✅ View all system users
2. ✅ Search and filter users
3. ✅ Manage diseases and descriptions
4. ✅ Monitor all assessments
5. ✅ Track consultations
6. ✅ View system statistics
7. ✅ Access Django admin panel

---

## 🎯 Sample Workflow

### 1. Patient Creates Account
- Click "Register"
- Select "Patient" role
- Fill in details
- Confirm email

### 2. Patient Completes Profile
- Login to patient dashboard
- Click "Update Profile"
- Add health information
- Save

### 3. Patient Takes Assessment
- Click "New Assessment"
- Select water source
- Check symptoms
- Enter duration
- Submit

### 4. Patient Gets Results
- View risk level (Low/Medium/High)
- See suspected diseases
- Read recommendations
- View disease information

### 5. Patient Requests Consultation
- Click "Request Consultation"
- Select assessment
- Submit request

### 6. Doctor Reviews Request
- Login to doctor portal
- View pending consultations
- Click "View & Respond"
- Add diagnosis and prescription
- Update status to "completed"

### 7. Patient Sees Response
- Check consultations
- View doctor's response
- Read diagnosis and prescription

---

## 🛠️ File Structure

```
Unit1/
├── manage.py                          # Django management script
├── db.sqlite3                         # Database (created after migrate)
├── README.md                          # Project documentation
├── SETUP.md                           # This file
│
├── Unit1/                             # Project settings
│   ├── settings.py                    # Django settings
│   ├── urls.py                        # URL routing
│   ├── wsgi.py                        # WSGI configuration
│   └── asgi.py                        # ASGI configuration
│
├── myapp/                             # Main application
│   ├── models.py                      # Database models
│   ├── views.py                       # View functions
│   ├── forms.py                       # Django forms
│   ├── urls.py                        # App URL patterns
│   ├── admin.py                       # Admin configuration
│   ├── tests.py                       # Tests
│   ├── management/
│   │   └── commands/
│   │       └── populate_data.py       # Initial data population
│   └── migrations/                    # Database migrations
│
├── templates/                         # HTML templates
│   └── myapp/
│       ├── base.html                  # Base template
│       ├── home.html                  # Home page
│       ├── login.html                 # Login page
│       ├── register.html              # Registration page
│       ├── patient/                   # Patient templates
│       │   ├── dashboard.html
│       │   ├── symptom_checker.html
│       │   ├── assessment_result.html
│       │   ├── assessments.html
│       │   ├── consultations.html
│       │   ├── request_consultation.html
│       │   └── profile.html
│       ├── doctor/                    # Doctor templates
│       │   ├── dashboard.html
│       │   ├── consultations.html
│       │   ├── consultation_detail.html
│       │   └── patients.html
│       └── admin/                     # Admin templates
│           ├── dashboard.html
│           ├── users.html
│           ├── user_detail.html
│           ├── diseases.html
│           ├── disease_detail.html
│           ├── assessments.html
│           └── consultations.html
│
└── static/                            # Static files (CSS, JS, images)
```

---

## 🐛 Common Issues & Solutions

### Migration Errors
```bash
# Reset migrations
rm db.sqlite3
python manage.py makemigrations
python manage.py migrate
python manage.py populate_data
```

### Port Already in Use
```bash
# Use different port
python manage.py runserver 8001
```

### Import Errors
```bash
# Reinstall dependencies
pip install --upgrade django pillow
```

### Template Not Found
```bash
# Ensure TEMPLATES setting includes app_dirs: True in settings.py
```

---

## 📞 Support & Help

- **Documentation**: Check README.md
- **Admin Panel**: http://127.0.0.1:8000/admin/
- **Django Docs**: https://docs.djangoproject.com/

---

## ✨ What's Included

✅ Full-featured Django application  
✅ Three separate portals (Patient, Doctor, Admin)  
✅ Database models for users, assessments, consultations  
✅ Responsive Bootstrap 5 design  
✅ Authentication and authorization  
✅ Medical assessment algorithm  
✅ Sample data with 10 diseases  
✅ Admin management interface  
✅ Beautiful UI with icons and colors  
✅ Mobile-friendly responsive layout  

---

**Enjoy your Water-Borne Disease Detection System! 🎉**
