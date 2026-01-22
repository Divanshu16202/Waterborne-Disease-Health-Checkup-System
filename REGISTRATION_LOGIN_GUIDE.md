# Registration & Login System Guide

## Overview
The system now has a complete registration and login workflow where new users (patients and doctors) can register through the web interface, appear in the admin panel, and login to their respective portals.

---

## User Registration Flow

### 1. **Register as Patient**
- Go to: `http://127.0.0.1:8000/register/`
- Select **Patient** role
- Fill in required fields:
  - Username (unique)
  - Email (unique)
  - First Name
  - Last Name
  - Phone Number
  - Address
  - Password (with confirmation)
- Click **Register**
- User is saved to database with `role='patient'`
- A `PatientProfile` is automatically created
- User can now login

### 2. **Register as Doctor**
- Go to: `http://127.0.0.1:8000/register/`
- Select **Doctor** role
- Additional fields appear:
  - Specialization (e.g., "Infectious Disease", "Internal Medicine")
  - Medical License Number
- Fill all required fields and click **Register**
- User is saved to database with `role='doctor'`
- User can now login

### 3. **Admin Registration**
- Admin accounts **cannot** be created through the web interface
- Use Django management command:
  ```bash
  python manage.py createsuperuser
  ```
  Or create a staff user through Django admin panel

---

## Login Flow

### 1. **Login Page**
- Go to: `http://127.0.0.1:8000/login/`
- Enter Username and Password
- Click **Login**

### 2. **Role-Based Redirect**
After successful login, users are automatically redirected based on their role:

| Role | Redirect URL | Portal |
|------|-------------|--------|
| **Patient** | `/patient/dashboard/` | Patient Dashboard |
| **Doctor** | `/doctor/dashboard/` | Doctor Dashboard |
| **Admin** | `/admin/dashboard/` | Admin Dashboard |

---

## Admin Panel - View Registered Users

### Access Admin Panel
1. Go to: `http://127.0.0.1:8000/admin/`
2. Login with admin/superuser credentials
3. Navigate to **Users** section

### User Information Available in Admin
For each user, admins can see:
- **Username** - Login username
- **Email** - User email
- **Role** - Patient | Doctor | Admin
- **First Name & Last Name**
- **Phone** - Contact number
- **Address** - User address
- **Staff Status** - Is staff member?
- **Active Status** - Account enabled?
- **Specialization** (Doctors only) - Medical specialty
- **License Number** (Doctors only) - Medical license
- **Is Verified** - Account verification status
- **Date Joined** - Registration date
- **Last Login** - Last login time

### Admin Actions
Admins can:
- ✅ View all registered users
- ✅ Filter users by role (Patient/Doctor/Admin)
- ✅ Search users by username or email
- ✅ Edit user information
- ✅ Verify doctor accounts
- ✅ Deactivate user accounts
- ✅ Change user passwords
- ✅ Promote/demote user roles

---

## Complete Workflow Example

### Step 1: New Patient Registration
```
1. Patient visits http://127.0.0.1:8000/register/
2. Selects "Patient" role
3. Fills in details:
   - Username: john_doe
   - Email: john@example.com
   - First Name: John
   - Last Name: Doe
   - Phone: 9876543210
   - Address: 123 Main St
   - Password: secure_pass123
4. Clicks Register
```

### Step 2: User Stored in Admin
```
Admin can now see in /admin/myapp/user/:
- Username: john_doe
- Email: john@example.com
- Role: patient
- Status: active
- First Name: John
- Date Joined: 2026-01-17
```

### Step 3: Patient Login
```
1. Patient visits http://127.0.0.1:8000/login/
2. Enters:
   - Username: john_doe
   - Password: secure_pass123
3. System authenticates and redirects to:
   http://127.0.0.1:8000/patient/dashboard/
```

### Step 4: Access Patient Portal
Patient can now access:
- ✅ Dashboard with health stats
- ✅ Symptom Checker
- ✅ Request Consultation with doctors
- ✅ View Assessment Results
- ✅ Profile Management
- ✅ Disease Reporting

---

## Doctor Registration Example

### Step 1: Doctor Registration
```
1. Doctor visits http://127.0.0.1:8000/register/
2. Selects "Doctor" role
3. Fills in all patient fields plus:
   - Specialization: Infectious Disease
   - License Number: MED-2025-12345
4. Clicks Register
```

### Step 2: Admin Verification (Optional)
```
Admin can verify the doctor in /admin/:
- View specialization
- Verify license number
- Check is_verified status
- Can toggle verified status
```

### Step 3: Doctor Login & Portal Access
```
1. Doctor login at http://127.0.0.1:8000/login/
2. Redirected to http://127.0.0.1:8000/doctor/dashboard/
3. Doctor can now:
   - View pending consultations
   - Approve/reject consultation requests
   - Respond with diagnosis & prescription
   - View patient profiles
   - Manage consultations
```

---

## User ID Usage

Each registered user gets:
- **Username** - Used for login (unique)
- **Database ID** - Internal reference (unique)
- **Email** - Can be used for notifications
- **Role** - Determines portal access

These credentials allow:
- ✅ Login to respective portal (Patient/Doctor)
- ✅ Admin reference for support
- ✅ Data association in database
- ✅ Role-based permissions

---

## Security Features

✅ **Password Hashing** - Passwords securely hashed with Django's PBKDF2  
✅ **Role-Based Access** - Users can only access their role's portal  
✅ **Login Required** - Protected pages require authentication  
✅ **CSRF Protection** - Cross-site request forgery protection  
✅ **Session Management** - Secure session handling  

---

## Troubleshooting

### Issue: Registration fails with "Username already exists"
- Solution: Choose a different username that hasn't been registered before

### Issue: Login fails with "Invalid username or password"
- Solution: Ensure:
  - Username is spelled correctly (case-sensitive)
  - Password is correct (case-sensitive)
  - User account is active (check admin panel)

### Issue: User not appearing in admin panel
- Solution: 
  - Clear browser cache and refresh
  - Verify user was saved (check database)
  - Check if user is marked as active

### Issue: Patient dashboard shows error about missing profile
- Solution: Already fixed! System now auto-creates PatientProfile

---

## URLs Reference

| Page | URL | Access |
|------|-----|--------|
| Home | `/` | Public |
| Register | `/register/` | Public |
| Login | `/login/` | Public |
| Logout | `/logout/` | Authenticated |
| Admin Login | `/admin/login/` | Public |
| Admin Panel | `/admin/` | Admin only |
| Patient Dashboard | `/patient/dashboard/` | Patient only |
| Doctor Dashboard | `/doctor/dashboard/` | Doctor only |
| Disease Map | `/disease-map/` | All users |
| Report Disease | `/report-disease/` | Authenticated |

