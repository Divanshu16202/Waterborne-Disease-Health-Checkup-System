from django.urls import path
from . import views

urlpatterns = [
    # Home & Auth
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.login_home, name='login'),
    path('patient-login/', views.patient_login, name='patient_login'),
    path('doctor-login/', views.doctor_login, name='doctor_login'),
    path('logout/', views.user_logout, name='logout'),
    
    # 👨‍⚕️ DOCTOR PORTAL
    path('doctor/dashboard/', views.doctor_dashboard, name='doctor_dashboard'),
    path('doctor/consultations/', views.doctor_consultations, name='doctor_consultations'),
    path('doctor/consultation/<int:consultation_id>/', views.doctor_consultation_detail, name='doctor_consultation_detail'),
    path('doctor/patients/', views.doctor_patients, name='doctor_patients'),
    
    # 👨‍💼 PATIENT PORTAL
    path('patient/dashboard/', views.patient_dashboard, name='patient_dashboard'),
    path('patient/symptom-checker/', views.symptom_checker, name='symptom_checker'),
    path('patient/assessment/<int:assessment_id>/', views.assessment_result, name='assessment_result'),
    path('patient/assessments/', views.patient_assessments, name='patient_assessments'),
    path('patient/request-consultation/', views.request_consultation, name='request_consultation'),
    path('patient/consultations/', views.patient_consultations, name='patient_consultations'),
    path('patient/profile/', views.patient_profile, name='patient_profile'),
    
    # 🛡️ ADMIN PORTAL
    path('admin/dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin/users/', views.admin_users, name='admin_users'),
    path('admin/user/<int:user_id>/', views.admin_user_detail, name='admin_user_detail'),
    path('admin/diseases/', views.admin_diseases, name='admin_diseases'),
    path('admin/disease/<int:disease_id>/', views.admin_disease_detail, name='admin_disease_detail'),
    path('admin/assessments/', views.admin_assessments, name='admin_assessments'),
    path('admin/consultations/', views.admin_consultations, name='admin_consultations'),
    
    # 📊 DISEASE REPORTING & STATISTICS
    path('report-disease/', views.report_disease, name='report_disease'),
    path('disease-map/', views.disease_map, name='disease_map'),
    path('my-reports/', views.my_reports, name='my_reports'),
]
