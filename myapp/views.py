from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from django.db.models import Q, Count
from django.utils import timezone
from datetime import timedelta
import json

from .models import (
    User, Disease, Assessment, Consultation, PatientProfile, 
    AssessmentResult, UserActivity, WaterSource, Notification, DiseaseReport, DiseaseStatistics
)
from .forms import (
    UserRegistrationForm, DoctorRegistrationForm, AssessmentForm,
    ConsultationForm, ConsultationResponseForm, PatientProfileForm, UserProfileForm, DiseaseReportForm
)


# =========================
# 🏠 HOME PAGE
# =========================
def home(request):
    if request.user.is_authenticated:
        if request.user.role == 'patient':
            return redirect('patient_dashboard')
        elif request.user.role == 'doctor':
            return redirect('doctor_dashboard')
        elif request.user.role == 'admin':
            return redirect('admin_dashboard')
    
    total_diseases = Disease.objects.count()
    recent_assessments = Assessment.objects.count()
    
    context = {
        'total_diseases': total_diseases,
        'recent_assessments': recent_assessments,
    }
    return render(request, 'myapp/home.html', context)


# =========================
# 👤 AUTHENTICATION VIEWS
# =========================
@require_http_methods(["GET", "POST"])
def register(request):
    if request.method == 'POST':
        role = request.POST.get('role', 'patient')
        
        if role == 'doctor':
            form = DoctorRegistrationForm(request.POST)
        else:
            form = UserRegistrationForm(request.POST)
        
        if form.is_valid():
            user = form.save(commit=False)
            user.role = role  # Set the role explicitly
            user.save()
            
            if role == 'patient':
                PatientProfile.objects.create(user=user)
            
            messages.success(request, f'Registration successful as {role.upper()}! Please log in.')
            return redirect('login')
        else:
            # Create specific error messages for each missing/invalid field
            for field, errors in form.errors.items():
                # Convert field name to readable format
                field_label = field.replace('_', ' ').title()
                
                for error in errors:
                    # Check if field is empty or invalid
                    if 'required' in str(error).lower() or 'is required' in str(error).lower():
                        error_msg = f"{field_label} is left"
                    elif 'already exists' in str(error).lower() or 'already registered' in str(error).lower():
                        error_msg = f"{field_label} already exists"
                    else:
                        # Use the specific error message from the form
                        error_msg = f"{field_label}: {error}"
                    
                    messages.error(request, error_msg)
    else:
        form = UserRegistrationForm()
    
    return render(request, 'myapp/register.html', {'form': form})


@require_http_methods(["GET", "POST"])
def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        # Validate that username and password are provided
        if not username or not password:
            messages.error(request, 'Please provide both username and password.')
            return render(request, 'myapp/login.html')
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            # Prevent superusers from logging in through patient/doctor portal
            if user.is_superuser or user.is_staff:
                messages.error(request, 'Admin accounts cannot login through this portal. Please use /admin/ instead.')
                return render(request, 'myapp/login.html')
            
            login(request, user)
            messages.success(request, f'Welcome back, {user.first_name or user.username}!')
            
            # Redirect based on role
            if user.role == 'patient':
                return redirect('patient_dashboard')
            elif user.role == 'doctor':
                return redirect('doctor_dashboard')
            elif user.role == 'admin':
                return redirect('admin_dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'myapp/login.html')


@require_http_methods(["GET"])
def login_home(request):
    """Home page to select between patient and doctor login"""
    if request.user.is_authenticated:
        if request.user.role == 'patient':
            return redirect('patient_dashboard')
        elif request.user.role == 'doctor':
            return redirect('doctor_dashboard')
        elif request.user.role == 'admin':
            return redirect('admin_dashboard')
    
    return render(request, 'myapp/login_home.html')


@require_http_methods(["GET", "POST"])
def patient_login(request):
    """Patient-specific login view"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        # Check for missing fields with specific messages
        if not username and not password:
            messages.error(request, 'Username and Password are left')
            return render(request, 'myapp/patient_login.html')
        elif not username:
            messages.error(request, 'Username is left')
            return render(request, 'myapp/patient_login.html')
        elif not password:
            messages.error(request, 'Password is left')
            return render(request, 'myapp/patient_login.html')
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            # Check if user is a patient
            if user.role != 'patient':
                messages.error(request, 'Invalid credentials for patient portal. Please use the correct portal.')
                return render(request, 'myapp/patient_login.html')
            
            if user.is_superuser or user.is_staff:
                messages.error(request, 'Admin accounts cannot login through this portal. Please use /admin/ instead.')
                return render(request, 'myapp/patient_login.html')
            
            login(request, user)
            messages.success(request, f'Welcome back, {user.first_name or user.username}!')
            return redirect('patient_dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'myapp/patient_login.html')


@require_http_methods(["GET", "POST"])
def doctor_login(request):
    """Doctor-specific login view"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        # Check for missing fields with specific messages
        if not username and not password:
            messages.error(request, 'Username and Password are left')
            return render(request, 'myapp/doctor_login.html')
        elif not username:
            messages.error(request, 'Username is left')
            return render(request, 'myapp/doctor_login.html')
        elif not password:
            messages.error(request, 'Password is left')
            return render(request, 'myapp/doctor_login.html')
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            # Check if user is a doctor
            if user.role != 'doctor':
                messages.error(request, 'Invalid credentials for doctor portal. Please use the correct portal.')
                return render(request, 'myapp/doctor_login.html')
            
            if user.is_superuser or user.is_staff:
                messages.error(request, 'Admin accounts cannot login through this portal. Please use /admin/ instead.')
                return render(request, 'myapp/doctor_login.html')
            
            login(request, user)
            messages.success(request, f'Welcome back, Dr. {user.first_name or user.username}!')
            return redirect('doctor_dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'myapp/doctor_login.html')


@login_required
def user_logout(request):
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('home')


# =========================
# 👨‍⚕️ DOCTOR PORTAL
# =========================
@login_required
def doctor_dashboard(request):
    if request.user.role != 'doctor':
        messages.error(request, 'Access denied. Doctor portal only.')
        return redirect('home')
    
    pending_consultations = Consultation.objects.filter(
        doctor=request.user, status__in=['pending', 'approved']
    ).order_by('-requested_at')
    
    completed_consultations = Consultation.objects.filter(
        doctor=request.user, status='completed'
    ).count()
    
    total_patients = Consultation.objects.filter(doctor=request.user).values('patient').distinct().count()
    
    # Calculate success rate
    total_consultations = pending_consultations.count() + completed_consultations
    success_rate = 0
    if total_consultations > 0:
        success_rate = round((completed_consultations / total_consultations) * 100)
    
    # Recent activity
    recent_activity = UserActivity.objects.filter(user=request.user).order_by('-created_at')[:5]
    
    # Format activity types for display (replace underscores with spaces and uppercase)
    for activity in recent_activity:
        activity.display_type = activity.activity_type.replace('_', ' ').upper()
    
    context = {
        'pending_consultations': pending_consultations,
        'completed_consultations': completed_consultations,
        'total_patients': total_patients,
        'success_rate': success_rate,
        'recent_activity': recent_activity,
    }
    return render(request, 'myapp/doctor/dashboard.html', context)


@login_required
def doctor_consultations(request):
    if request.user.role != 'doctor':
        return redirect('home')
    
    status_filter = request.GET.get('status', 'all')
    
    consultations = Consultation.objects.filter(doctor=request.user).order_by('-requested_at')
    
    if status_filter != 'all':
        consultations = consultations.filter(status=status_filter)
    
    context = {
        'consultations': consultations,
        'status_filter': status_filter,
    }
    return render(request, 'myapp/doctor/consultations.html', context)


@login_required
def doctor_consultation_detail(request, consultation_id):
    if request.user.role != 'doctor':
        return redirect('home')
    
    consultation = get_object_or_404(Consultation, id=consultation_id, doctor=request.user)
    
    if request.method == 'POST':
        form = ConsultationResponseForm(request.POST, instance=consultation)
        if form.is_valid():
            form.save()
            if consultation.status == 'completed':
                consultation.completed_at = timezone.now()
                consultation.save()
                UserActivity.objects.create(
                    user=request.user,
                    activity_type='consultation_completed',
                    description=f'Completed consultation for {consultation.patient.username}'
                )
            messages.success(request, 'Consultation updated successfully!')
            return redirect('doctor_consultations')
    else:
        form = ConsultationResponseForm(instance=consultation)
    
    context = {
        'consultation': consultation,
        'form': form,
    }
    return render(request, 'myapp/doctor/consultation_detail.html', context)


@login_required
def doctor_patients(request):
    if request.user.role != 'doctor':
        return redirect('home')
    
    patients = User.objects.filter(
        role='patient',
        consultations__doctor=request.user
    ).distinct()
    
    context = {'patients': patients}
    return render(request, 'myapp/doctor/patients.html', context)


# =========================
# 👨‍💼 PATIENT PORTAL
# =========================
@login_required
def patient_dashboard(request):
    if request.user.role != 'patient':
        messages.error(request, 'Access denied. Patient portal only.')
        return redirect('home')
    
    # Get patient statistics
    total_assessments = Assessment.objects.filter(patient=request.user).count()
    pending_consultations = Consultation.objects.filter(
        patient=request.user, status='pending'
    ).count()
    
    recent_assessments = Assessment.objects.filter(patient=request.user).order_by('-created_at')[:3]
    recent_consultations = Consultation.objects.filter(patient=request.user).order_by('-requested_at')[:3]
    
    # Get or create patient profile
    patient_profile, created = PatientProfile.objects.get_or_create(user=request.user)
    
    context = {
        'total_assessments': total_assessments,
        'pending_consultations': pending_consultations,
        'recent_assessments': recent_assessments,
        'recent_consultations': recent_consultations,
        'patient_profile': patient_profile,
    }
    return render(request, 'myapp/patient/dashboard.html', context)


@login_required
def symptom_checker(request):
    if request.user.role != 'patient':
        return redirect('home')
    
    if request.method == 'POST':
        form = AssessmentForm(request.POST)
        if form.is_valid():
            assessment = form.save(commit=False)
            assessment.patient = request.user
            
            # Join selected symptoms
            symptoms = form.cleaned_data.get('symptoms_list', [])
            assessment.symptoms = ','.join(symptoms)
            
            if form.cleaned_data.get('other_symptoms'):
                assessment.other_symptoms = form.cleaned_data.get('other_symptoms')
            
            # Simple disease prediction based on symptoms and water source
            assessment.risk_level = predict_risk_level(symptoms, assessment.water_source.risk_level)
            assessment.recommendation = generate_recommendation(symptoms, assessment.water_source)
            
            # Save assessment first before using many-to-many relationship
            assessment.save()
            
            # Now set the many-to-many relationship after saving
            assessment.suspected_diseases.set(predict_diseases(symptoms))
            
            # Create assessment result for records
            AssessmentResult.objects.create(
                user=request.user,
                assessment=assessment,
                symptoms=assessment.symptoms,
                water_source=str(assessment.water_source),
                predicted_disease=', '.join([d.name for d in assessment.suspected_diseases.all()]),
                risk_level=assessment.risk_level,
            )
            
            UserActivity.objects.create(
                user=request.user,
                activity_type='assessment_created',
                description='Completed symptom assessment'
            )
            
            messages.success(request, 'Assessment completed! View results below.')
            return redirect('assessment_result', assessment_id=assessment.id)
    else:
        form = AssessmentForm()
    
    context = {'form': form}
    return render(request, 'myapp/patient/symptom_checker.html', context)


@login_required
def assessment_result(request, assessment_id):
    if request.user.role != 'patient':
        return redirect('home')
    
    assessment = get_object_or_404(Assessment, id=assessment_id, patient=request.user)
    
    # Split symptoms string into a list for easier template rendering
    symptoms_list = assessment.symptoms.split(',') if assessment.symptoms else []
    
    context = {
        'assessment': assessment,
        'symptoms_list': symptoms_list,
        'diseases': assessment.suspected_diseases.all(),
    }
    return render(request, 'myapp/patient/assessment_result.html', context)


@login_required
def patient_assessments(request):
    if request.user.role != 'patient':
        return redirect('home')
    
    assessments = Assessment.objects.filter(patient=request.user).order_by('-created_at')
    
    context = {'assessments': assessments}
    return render(request, 'myapp/patient/assessments.html', context)


@login_required
def request_consultation(request):
    if request.user.role != 'patient':
        return redirect('home')
    
    if request.method == 'POST':
        form = ConsultationForm(request.user, request.POST)
        if form.is_valid():
            consultation = form.save(commit=False)
            consultation.patient = request.user
            consultation.save()
            
            UserActivity.objects.create(
                user=request.user,
                activity_type='consultation_requested',
                description='Requested doctor consultation'
            )
            
            messages.success(request, 'Consultation request sent! A doctor will review it soon.')
            return redirect('patient_consultations')
    else:
        form = ConsultationForm(request.user)
    
    context = {'form': form}
    return render(request, 'myapp/patient/request_consultation.html', context)


@login_required
def patient_consultations(request):
    if request.user.role != 'patient':
        return redirect('home')
    
    consultations = Consultation.objects.filter(patient=request.user).order_by('-requested_at')
    
    context = {'consultations': consultations}
    return render(request, 'myapp/patient/consultations.html', context)


@login_required
def patient_profile(request):
    if request.user.role != 'patient':
        return redirect('home')
    
    try:
        patient_profile = PatientProfile.objects.get(user=request.user)
    except PatientProfile.DoesNotExist:
        patient_profile = PatientProfile.objects.create(user=request.user)
    
    if request.method == 'POST':
        form = PatientProfileForm(request.POST, instance=patient_profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('patient_profile')
    else:
        form = PatientProfileForm(instance=patient_profile)
    
    context = {
        'form': form,
        'patient_profile': patient_profile,
    }
    return render(request, 'myapp/patient/profile.html', context)


# =========================
# 🛡️ ADMIN PORTAL
# =========================
@login_required
def admin_dashboard(request):
    if request.user.role != 'admin':
        messages.error(request, 'Access denied. Admin portal only.')
        return redirect('home')
    
    # Statistics
    total_users = User.objects.count()
    total_patients = User.objects.filter(role='patient').count()
    total_doctors = User.objects.filter(role='doctor').count()
    total_diseases = Disease.objects.count()
    total_assessments = Assessment.objects.count()
    total_consultations = Consultation.objects.count()
    
    # Recent data
    recent_assessments = Assessment.objects.order_by('-created_at')[:5]
    recent_consultations = Consultation.objects.order_by('-requested_at')[:5]
    recent_users = User.objects.order_by('-date_joined')[:5]
    
    context = {
        'total_users': total_users,
        'total_patients': total_patients,
        'total_doctors': total_doctors,
        'total_diseases': total_diseases,
        'total_assessments': total_assessments,
        'total_consultations': total_consultations,
        'recent_assessments': recent_assessments,
        'recent_consultations': recent_consultations,
        'recent_users': recent_users,
    }
    return render(request, 'myapp/admin/dashboard.html', context)


@login_required
def admin_users(request):
    if request.user.role != 'admin':
        return redirect('home')
    
    role_filter = request.GET.get('role', 'all')
    search = request.GET.get('search', '')
    
    users = User.objects.exclude(id=request.user.id)
    
    if role_filter != 'all':
        users = users.filter(role=role_filter)
    
    if search:
        users = users.filter(
            Q(username__icontains=search) | 
            Q(email__icontains=search) | 
            Q(first_name__icontains=search)
        )
    
    context = {
        'users': users,
        'role_filter': role_filter,
        'search': search,
    }
    return render(request, 'myapp/admin/users.html', context)


@login_required
def admin_user_detail(request, user_id):
    if request.user.role != 'admin':
        return redirect('home')
    
    user = get_object_or_404(User, id=user_id)
    
    # Get relevant data
    if user.role == 'patient':
        assessments = Assessment.objects.filter(patient=user).count()
        consultations = Consultation.objects.filter(patient=user).count()
        context = {
            'user': user,
            'assessments': assessments,
            'consultations': consultations,
        }
    elif user.role == 'doctor':
        consultations = Consultation.objects.filter(doctor=user).count()
        context = {
            'user': user,
            'consultations': consultations,
        }
    else:
        context = {'user': user}
    
    return render(request, 'myapp/admin/user_detail.html', context)


@login_required
def admin_diseases(request):
    if request.user.role != 'admin':
        return redirect('home')
    
    diseases = Disease.objects.all().order_by('name')
    
    context = {'diseases': diseases}
    return render(request, 'myapp/admin/diseases.html', context)


@login_required
def admin_disease_detail(request, disease_id):
    if request.user.role != 'admin':
        return redirect('home')
    
    disease = get_object_or_404(Disease, id=disease_id)
    
    # Get related assessments
    related_assessments = Assessment.objects.filter(suspected_diseases=disease).count()
    
    context = {
        'disease': disease,
        'related_assessments': related_assessments,
    }
    return render(request, 'myapp/admin/disease_detail.html', context)


@login_required
def admin_assessments(request):
    if request.user.role != 'admin':
        return redirect('home')
    
    risk_filter = request.GET.get('risk', 'all')
    
    assessments = Assessment.objects.select_related('patient').order_by('-created_at')
    
    if risk_filter != 'all':
        assessments = assessments.filter(risk_level=risk_filter)
    
    context = {
        'assessments': assessments,
        'risk_filter': risk_filter,
    }
    return render(request, 'myapp/admin/assessments.html', context)


@login_required
def admin_consultations(request):
    if request.user.role != 'admin':
        return redirect('home')
    
    status_filter = request.GET.get('status', 'all')
    
    consultations = Consultation.objects.select_related('patient', 'doctor').order_by('-requested_at')
    
    if status_filter != 'all':
        consultations = consultations.filter(status=status_filter)
    
    context = {
        'consultations': consultations,
        'status_filter': status_filter,
    }
    return render(request, 'myapp/admin/consultations.html', context)


# =========================
# 🛠️ HELPER FUNCTIONS
# =========================
def predict_risk_level(symptoms, water_source_risk):
    """Predict risk level based on symptoms and water source."""
    high_risk_symptoms = [
        'blood_in_stool', 'severe_dehydration', 'persistent_fever'
    ]
    
    medium_risk_symptoms = [
        'diarrhea', 'vomiting', 'abdominal_pain'
    ]
    
    high_risk_count = sum(1 for s in symptoms if s in high_risk_symptoms)
    medium_risk_count = sum(1 for s in symptoms if s in medium_risk_symptoms)
    
    if high_risk_count > 0 or water_source_risk == 'High':
        return 'High'
    elif medium_risk_count >= 2 or water_source_risk == 'Medium':
        return 'Medium'
    else:
        return 'Low'


def predict_diseases(symptoms):
    """Predict possible diseases based on symptoms."""
    disease_symptom_map = {
        'Cholera': ['diarrhea', 'vomiting', 'dehydration'],
        'Typhoid': ['fever', 'headache', 'abdominal_pain'],
        'Hepatitis A': ['fever', 'nausea', 'vomiting'],
        'Dysentery': ['diarrhea', 'blood_in_stool', 'abdominal_pain'],
        'Giardiasis': ['diarrhea', 'nausea', 'weakness'],
    }
    
    predicted = []
    for disease, disease_symptoms in disease_symptom_map.items():
        if any(s in symptoms for s in disease_symptoms):
            try:
                predicted.append(Disease.objects.get(name=disease))
            except Disease.DoesNotExist:
                pass
    
    return predicted if predicted else Disease.objects.all()[:3]


def generate_recommendation(symptoms, water_source):
    """Generate health recommendations."""
    recommendations = "Based on your assessment:\n\n"
    
    if 'blood_in_stool' in symptoms or 'severe_dehydration' in symptoms:
        recommendations += "⚠️ URGENT: Please seek immediate medical attention.\n\n"
    
    recommendations += "General Recommendations:\n"
    recommendations += "1. Stay hydrated with clean, boiled water\n"
    recommendations += "2. Avoid the water source you reported\n"
    recommendations += "3. Practice good hygiene (wash hands frequently)\n"
    recommendations += "4. Eat clean and properly cooked food\n"
    
    if water_source.risk_level == 'High':
        recommendations += "5. This water source is high-risk. Find an alternative source.\n"
    
    recommendations += "\n📞 Consider consulting a doctor if symptoms persist."
    
    return recommendations


# =========================
# 📊 DISEASE REPORTING & STATISTICS
# =========================
@login_required
@require_http_methods(["GET", "POST"])
def report_disease(request):
    """Allow users to report disease outbreaks in their area"""
    if request.method == 'POST':
        form = DiseaseReportForm(request.POST, request.FILES)
        if form.is_valid():
            report = form.save(commit=False)
            report.reporter = request.user
            report.save()
            
            # Update disease statistics
            stats, created = DiseaseStatistics.objects.get_or_create(
                city=report.city,
                state=report.state,
                disease=report.disease_type,
                defaults={'report_count': 1, 'affected_population': report.affected_count}
            )
            if not created:
                stats.report_count += 1
                stats.affected_population += report.affected_count
                stats.save()
            
            messages.success(request, 'Disease report submitted successfully!')
            return redirect('disease_map')
    else:
        form = DiseaseReportForm()
    
    context = {'form': form}
    return render(request, 'myapp/disease_report.html', context)


@require_http_methods(["GET"])
def disease_map(request):
    """Display disease reports on a map with statistics"""
    reports = DiseaseReport.objects.all().order_by('-created_at')
    statistics = DiseaseStatistics.objects.all()
    
    # Get unique cities and states for filter
    cities = set(reports.values_list('city', flat=True))
    states = set(reports.values_list('state', flat=True))
    
    # Get selected filters
    selected_city = request.GET.get('city', '')
    selected_state = request.GET.get('state', '')
    selected_disease = request.GET.get('disease', '')
    
    if selected_city:
        reports = reports.filter(city=selected_city)
        statistics = statistics.filter(city=selected_city)
    
    if selected_state:
        reports = reports.filter(state=selected_state)
        statistics = statistics.filter(state=selected_state)
    
    if selected_disease:
        reports = reports.filter(disease_type=selected_disease)
        statistics = statistics.filter(disease=selected_disease)
    
    # Prepare data for chart
    chart_data = {
        'labels': [],
        'datasets': [{
            'label': 'Number of Reports',
            'data': [],
            'backgroundColor': 'rgba(54, 162, 235, 0.5)',
            'borderColor': 'rgba(54, 162, 235, 1)',
            'borderWidth': 1
        }]
    }
    
    for stat in statistics[:10]:  # Top 10
        chart_data['labels'].append(f"{stat.disease} - {stat.city}")
        chart_data['datasets'][0]['data'].append(stat.report_count)
    
    context = {
        'reports': reports,
        'statistics': statistics,
        'cities': sorted(cities),
        'states': sorted(states),
        'selected_city': selected_city,
        'selected_state': selected_state,
        'selected_disease': selected_disease,
        'chart_data': json.dumps(chart_data),
    }
    return render(request, 'myapp/disease_map.html', context)


@login_required
@require_http_methods(["GET"])
def my_reports(request):
    """View user's own disease reports"""
    reports = request.user.disease_reports.all().order_by('-created_at')
    context = {'reports': reports}
    return render(request, 'myapp/my_reports.html', context)

