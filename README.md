# 💧 Water-Borne Disease Detection System

A comprehensive Django-based web application for detecting, assessing, and managing water-borne diseases with three distinct portals: **Patient**, **Doctor**, and **Admin**.

## 🌟 Features

### 👨‍💼 Patient Portal
- **Health Assessment**: Interactive symptom checker based on symptoms and water source
- **Risk Level Evaluation**: Automatic risk assessment (Low, Medium, High)
- **Doctor Consultation**: Request professional consultations for assessments
- **Health Profile**: Manage personal and medical information
- **Assessment History**: Track all past assessments and consultations
- **Disease Information**: Access detailed disease information and prevention tips

### 👨‍⚕️ Doctor Portal
- **Consultation Management**: View and respond to patient consultations
- **Patient Management**: Track and manage all assigned patients
- **Medical Responses**: Provide diagnosis, prescriptions, and medical notes
- **Dashboard**: Overview of pending and completed cases
- **Consultation Status**: Update consultation status (pending, approved, completed, rejected)

### 🛡️ Admin Portal
- **User Management**: Manage patients, doctors, and admins
- **Disease Management**: View and manage water-borne diseases
- **Assessment Monitoring**: Track all patient assessments
- **Consultation Oversight**: Monitor all doctor-patient consultations
- **System Statistics**: View key metrics and system health

## 🛠️ Tech Stack

- **Backend**: Django 4.x
- **Database**: SQLite3 (can be upgraded to PostgreSQL)
- **Frontend**: Bootstrap 5, HTML5, CSS3
- **Python Version**: 3.8+

## 📦 Installation & Setup

### 1. Prerequisites
```bash
pip install django pillow
```

### 2. Migrate Database
```bash
cd d:\DJANGO\Unit1
python manage.py makemigrations
python manage.py migrate
```

### 3. Create Admin User (Optional)
```bash
python manage.py createsuperuser
```

### 4. Populate Initial Data
```bash
python manage.py populate_data
```

This creates:
- **Admin User**: username: `admin`, password: `test@1234`
- **Test Patient**: username: `patient1`, password: `test@1234`
- **Test Doctor**: username: `doctor1`, password: `test@1234`
- **10 Water-Borne Diseases** with complete information
- **7 Water Sources** with risk levels

### 5. Run Development Server
```bash
python manage.py runserver
```

Access the application at: `http://127.0.0.1:8000/`

## 🎯 How to Use

### For Patients
1. **Register**: Create an account and select "Patient" role
2. **Complete Profile**: Add health information (age, blood type, medical history)
3. **Take Assessment**: Use the Symptom Checker
4. **View Results**: Get risk assessment and disease predictions
5. **Request Consultation**: Connect with doctors for professional advice

### For Doctors
1. **Register**: Create an account and select "Doctor" role
2. **View Consultations**: Access pending consultation requests
3. **Review Patient Data**: Check assessment details and medical history
4. **Provide Response**: Submit diagnosis, prescription, and medical notes
5. **Update Status**: Mark consultations as complete

### For Admins
1. **Login**: Use admin credentials
2. **Manage Users**: View and monitor all users
3. **Manage Diseases**: Add/edit disease information
4. **Monitor Assessments**: Track all patient assessments
5. **Overview**: View system statistics and activity

## 📊 Database Models

### User Model
- Custom user model with roles (Patient, Doctor, Admin)
- Phone, address, specialization (for doctors), license number

### Assessment Model
- Patient health assessments with symptoms and water source
- Risk level evaluation and suspected diseases
- Duration and body temperature tracking

### Consultation Model
- Doctor-patient consultation requests
- Status tracking (pending, approved, completed, rejected)
- Medical notes, diagnosis, and prescription storage

### Disease Model
- Comprehensive disease information
- Symptoms, prevention, treatment, and transmission details
- Severity levels (Low, Medium, High)

### PatientProfile Model
- Detailed patient health information
- Medical history, allergies, emergency contacts
- Demographics (age, gender, blood type)

## 🔐 Security Features

- Password hashing with Django's built-in authentication
- CSRF protection on all forms
- Role-based access control
- Secure user authentication
- Private patient health records
- Login required for protected views

## 🔄 Symptom Checking Algorithm

The system uses a rule-based approach:
1. **Symptom Analysis**: Matches reported symptoms with disease profiles
2. **Water Source Risk**: Evaluates water source contamination risk
3. **Duration Assessment**: Considers symptom duration
4. **Risk Calculation**: Combines factors for overall risk assessment

```
Risk Level = symptom_severity + water_source_risk + duration_factor
```

## 📱 Responsive Design

- Mobile-friendly Bootstrap 5 layout
- Works on desktop, tablet, and mobile devices
- Touch-friendly navigation and forms

## 🐛 Troubleshooting

### Issue: Migrations fail
**Solution**:
```bash
python manage.py makemigrations myapp
python manage.py migrate
```

### Issue: Static files not loading
**Solution**:
```bash
python manage.py collectstatic
```

### Issue: Database errors
**Solution**:
```bash
# Delete db.sqlite3 and start fresh
python manage.py migrate
python manage.py populate_data
```

## 📚 API Endpoints Overview

### Authentication
- `POST /login/` - User login
- `POST /logout/` - User logout
- `GET /register/` - Registration page

### Patient Endpoints
- `GET /patient/dashboard/` - Patient dashboard
- `GET /patient/symptom-checker/` - Symptom checker form
- `GET /patient/assessment/<id>/` - Assessment results
- `GET /patient/assessments/` - All assessments
- `POST /patient/request-consultation/` - Request doctor consultation
- `GET /patient/consultations/` - View consultations
- `GET /patient/profile/` - Patient profile

### Doctor Endpoints
- `GET /doctor/dashboard/` - Doctor dashboard
- `GET /doctor/consultations/` - List consultations
- `POST /doctor/consultation/<id>/` - Respond to consultation
- `GET /doctor/patients/` - View patients

### Admin Endpoints
- `GET /admin/dashboard/` - Admin dashboard
- `GET /admin/users/` - Manage users
- `GET /admin/diseases/` - Manage diseases
- `GET /admin/assessments/` - View assessments
- `GET /admin/consultations/` - View consultations

## 🚀 Future Enhancements

- [ ] Email notifications for consultations
- [ ] SMS alerts for high-risk assessments
- [ ] Real-time chat between doctors and patients
- [ ] Medical report PDF generation
- [ ] Vaccination tracking
- [ ] Geolocation-based disease mapping
- [ ] Machine learning for better disease prediction
- [ ] Multi-language support
- [ ] Video consultation support
- [ ] Integration with health insurance systems

## 📝 License

This project is open source and available under the MIT License.

## 👥 Support

For support, email: support@waterdiseasechecker.com

---

**Version**: 1.0.0  
**Last Updated**: January 8, 2026  
**Status**: Production Ready
