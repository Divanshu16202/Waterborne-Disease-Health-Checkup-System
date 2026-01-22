# 🔐 Authentication & Authorization Guide

## System Architecture

This healthcare application has **THREE SEPARATE USER SYSTEMS** with complete isolation:

```
┌─────────────────────────────────────────────────────────────┐
│                    Django Application                        │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  ┌────────────────┐  ┌────────────────┐  ┌────────────────┐ │
│  │   ADMIN PANEL  │  │  PATIENT PORTAL│  │  DOCTOR PORTAL │ │
│  │   (/admin/)    │  │  (/patient/)   │  │  (/doctor/)    │ │
│  └────────────────┘  └────────────────┘  └────────────────┘ │
│        ▲                    ▲                    ▲            │
│        │                    │                    │            │
│        │                    │                    │            │
│   Superuser ID        Patient ID            Doctor ID        │
│   (username only)     (username +           (username +      │
│                       password)             password)        │
│                                                               │
└─────────────────────────────────────────────────────────────┘
```

---

## 1️⃣ **ADMIN SYSTEM (Superuser)**

### Creation
```bash
python manage.py createsuperuser
```

### Access
- **URL**: `http://localhost:8000/admin/`
- **Username/Password**: Only the superuser credentials created above
- **Purpose**: 
  - Manage all users (patients, doctors)
  - View all assessments & consultations
  - Manage diseases & system settings
  - System administration

### Important Rules
❌ **Cannot** login through patient or doctor portal  
❌ **Cannot** access patient/doctor features  
✅ **Only** for administrative purposes

---

## 2️⃣ **PATIENT SYSTEM**

### Registration
1. Go to: `http://localhost:8000/register/`
2. Select role: **Patient**
3. Fill details:
   - Username (unique identifier)
   - Email
   - Password
   - First Name, Last Name
   - Phone, Address
   - Role: Patient

### Login
- **URL**: `http://localhost:8000/login/`
- **Credentials**: Username + Password (from registration)
- **Redirects to**: `/patient/dashboard/`

### Access Level
✅ Patient Dashboard  
✅ Symptom Checker (Health Assessment)  
✅ View Assessment Results  
✅ Request Consultation  
✅ View Consultations  
✅ Manage Health Profile  
❌ Doctor functions  
❌ Admin panel  

### Database Storage
- **Model**: `User` with `role='patient'`
- **Related**: `PatientProfile` for health info
- **Admin View**: `http://localhost:8000/admin/myapp/user/`

---

## 3️⃣ **DOCTOR SYSTEM**

### Registration
1. Go to: `http://localhost:8000/register/`
2. Select role: **Doctor**
3. Fill details:
   - Username (unique identifier)
   - Email
   - Password
   - First Name, Last Name
   - Phone, Address
   - **Specialization** (required for doctors)
   - **License Number** (required for doctors)
   - Role: Doctor

### Login
- **URL**: `http://localhost:8000/login/`
- **Credentials**: Username + Password (from registration)
- **Redirects to**: `/doctor/dashboard/`

### Access Level
✅ Doctor Dashboard  
✅ View Consultations (assigned)  
✅ Add Diagnosis & Prescription  
✅ View Patient Details  
✅ Manage Consultations  
❌ Patient functions  
❌ Admin panel  

### Database Storage
- **Model**: `User` with `role='doctor'`
- **Fields**: `specialization`, `license_number`
- **Admin View**: `http://localhost:8000/admin/myapp/user/`

---

## 🔒 **Security Features**

### 1. Role-Based Access Control (RBAC)
```python
# Every portal checks user role
if request.user.role != 'patient':
    return redirect('home')
```

### 2. Superuser Blocking
```python
# Prevents admin from using patient/doctor portal
if user.is_superuser or user.is_staff:
    messages.error(request, 'Admin accounts cannot login here')
    return redirect('home')
```

### 3. Login-Based Redirects
```
Patient Login → /patient/dashboard/
Doctor Login  → /doctor/dashboard/
Admin Login   → /admin/
```

### 4. Session Management
- Django's built-in session handling
- Secure password hashing
- CSRF protection

---

## 📝 **Test Credentials** (After populate_data)

| User Type | Username | Password | Access |
|-----------|----------|----------|--------|
| **Patient** | patient1 | test@1234 | Patient Portal |
| **Doctor** | doctor1 | test@1234 | Doctor Portal |
| **Admin** | admin | test@1234 | Admin Panel (`/admin/`) |

---

## 🛠️ **Workflow Examples**

### Patient Workflow
```
1. Register → patient1 / password123
2. Login with patient1 credentials
3. Auto-redirects to patient dashboard
4. Take symptom assessment
5. View results
6. Request consultation
7. View doctor response
```

### Doctor Workflow
```
1. Register → doctor1 / password123 + specialization
2. Login with doctor1 credentials
3. Auto-redirects to doctor dashboard
4. View pending consultations
5. Add diagnosis & prescription
6. Mark as completed
```

### Admin Workflow
```
1. Created superuser via manage.py createsuperuser
2. Go to /admin/ 
3. Login with superuser credentials
4. Manage all users and system
5. View all assessments & consultations
```

---

## ⚠️ **Important Notes**

1. **No mixing**: Admin superuser cannot be used as patient/doctor
2. **Separate accounts**: Each user type must register separately
3. **Unique usernames**: Username must be unique across all systems
4. **Role enforcement**: Backend strictly enforces role-based access
5. **Database**: All users stored in `myapp_user` table with role field

---

## 📊 **Data Visible in Admin Panel**

Admin can view and manage:
- ✅ All Users (with roles)
- ✅ Patient Profiles
- ✅ All Assessments
- ✅ All Consultations
- ✅ Diseases
- ✅ Water Sources
- ✅ User Activities
- ✅ Notifications

---

## 🔄 **Authentication Flow Diagram**

```
LOGIN PAGE
    ↓
User enters username + password
    ↓
Django authenticates credentials
    ↓
Check: Is superuser? 
   ├─ YES → Reject (admin only at /admin/)
   └─ NO → Continue
         ↓
      Check User Role
      ├─ patient → /patient/dashboard/
      ├─ doctor → /doctor/dashboard/
      └─ admin → /admin/dashboard/
```

---

**System is secure and fully operational!** ✅
