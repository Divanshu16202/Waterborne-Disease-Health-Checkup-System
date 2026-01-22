from django.db import models
from django.contrib.auth import get_user_model

# These are some useful helper utilities for testing the system

User = get_user_model()

# ============================================
# TESTING DATA EXAMPLES
# ============================================

# Example 1: Create a test patient
example_patient_creation = """
from django.contrib.auth import get_user_model
Patient = get_user_model()

patient = Patient.objects.create_user(
    username='testpatient',
    email='testpatient@example.com',
    password='SecurePass123',
    first_name='Test',
    last_name='Patient',
    role='patient',
    phone='+1-555-0100'
)
print(f'Created patient: {patient.username}')
"""

# Example 2: Create a test doctor
example_doctor_creation = """
from django.contrib.auth import get_user_model
Doctor = get_user_model()

doctor = Doctor.objects.create_user(
    username='testdoctor',
    email='testdoctor@example.com',
    password='SecurePass123',
    first_name='Dr.',
    last_name='Test',
    role='doctor',
    specialization='Infectious Diseases',
    license_number='MD123456',
    phone='+1-555-0101'
)
print(f'Created doctor: {doctor.username}')
"""

# Example 3: Create a patient assessment
example_assessment_creation = """
from django.contrib.auth import get_user_model
from myapp.models import Assessment, WaterSource, Disease

User = get_user_model()
patient = User.objects.get(username='testpatient')
water_source = WaterSource.objects.get(name='well_water')

assessment = Assessment.objects.create(
    patient=patient,
    water_source=water_source,
    symptoms='fever,diarrhea,vomiting',
    duration_days=3,
    temperature=38.5,
    risk_level='Medium'
)

# Add suspected diseases
diseases = Disease.objects.filter(name__in=['Cholera', 'Typhoid'])
assessment.suspected_diseases.set(diseases)

print(f'Created assessment: {assessment.id}')
"""

# Example 4: Create a consultation request
example_consultation_creation = """
from django.contrib.auth import get_user_model
from myapp.models import Consultation, Assessment

User = get_user_model()
patient = User.objects.get(username='testpatient')
doctor = User.objects.get(username='testdoctor')
assessment = Assessment.objects.first()

consultation = Consultation.objects.create(
    patient=patient,
    doctor=doctor,
    assessment=assessment,
    status='pending',
    priority='Medium'
)

print(f'Created consultation: {consultation.id}')
"""

# Example 5: Doctor provides response
example_doctor_response = """
from myapp.models import Consultation

consultation = Consultation.objects.first()
consultation.doctor_notes = 'Patient shows signs of cholera infection'
consultation.diagnosis = 'Likely Cholera infection'
consultation.prescription = '''
1. Oral Rehydration Therapy (ORT)
2. Tetracycline 500mg 4 times daily for 3 days
3. Monitor for severe dehydration
'''
consultation.status = 'completed'
consultation.save()

print('Consultation response saved')
"""

# Example 6: View all patients
example_view_patients = """
from django.contrib.auth import get_user_model

User = get_user_model()
patients = User.objects.filter(role='patient')

for patient in patients:
    print(f'{patient.username}: {patient.email}')
"""

# Example 7: View all consultations
example_view_consultations = """
from myapp.models import Consultation

consultations = Consultation.objects.all()

for consultation in consultations:
    print(f'Patient: {consultation.patient.username}')
    print(f'Doctor: {consultation.doctor.username if consultation.doctor else "Unassigned"}')
    print(f'Status: {consultation.status}')
    print('---')
"""

# Example 8: Filter high-risk assessments
example_high_risk_assessments = """
from myapp.models import Assessment

high_risk = Assessment.objects.filter(risk_level='High')

for assessment in high_risk:
    print(f'{assessment.patient.username}: {assessment.risk_level}')
    print(f'Water Source: {assessment.water_source.name}')
    print('---')
"""

# Example 9: Get assessment statistics
example_assessment_stats = """
from myapp.models import Assessment

total_assessments = Assessment.objects.count()
high_risk_count = Assessment.objects.filter(risk_level='High').count()
medium_risk_count = Assessment.objects.filter(risk_level='Medium').count()
low_risk_count = Assessment.objects.filter(risk_level='Low').count()

print(f'Total Assessments: {total_assessments}')
print(f'High Risk: {high_risk_count}')
print(f'Medium Risk: {medium_risk_count}')
print(f'Low Risk: {low_risk_count}')
"""

# Example 10: Create patient profile
example_patient_profile = """
from django.contrib.auth import get_user_model
from myapp.models import PatientProfile

User = get_user_model()
patient = User.objects.get(username='testpatient')

profile, created = PatientProfile.objects.get_or_create(
    user=patient,
    defaults={
        'age': 28,
        'gender': 'M',
        'blood_type': 'O+',
        'medical_history': 'Hypertension',
        'allergies': 'Penicillin',
        'emergency_contact': '+1-555-9999'
    }
)

if created:
    print(f'Created profile for {patient.username}')
else:
    print(f'Profile already exists for {patient.username}')
"""

print("""
==============================================
TESTING EXAMPLES
==============================================

To run these examples, use Django shell:
    python manage.py shell

Then paste the code from example_variable below:
""")

print("\n1. CREATE TEST PATIENT:")
print(example_patient_creation)

print("\n2. CREATE TEST DOCTOR:")
print(example_doctor_creation)

print("\n3. CREATE ASSESSMENT:")
print(example_assessment_creation)

print("\n4. CREATE CONSULTATION:")
print(example_consultation_creation)

print("\n5. DOCTOR PROVIDES RESPONSE:")
print(example_doctor_response)

print("\n6. VIEW ALL PATIENTS:")
print(example_view_patients)

print("\n7. VIEW ALL CONSULTATIONS:")
print(example_view_consultations)

print("\n8. VIEW HIGH-RISK ASSESSMENTS:")
print(example_high_risk_assessments)

print("\n9. ASSESSMENT STATISTICS:")
print(example_assessment_stats)

print("\n10. CREATE PATIENT PROFILE:")
print(example_patient_profile)
