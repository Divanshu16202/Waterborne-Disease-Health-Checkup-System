from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings

# =========================
# Custom User Model
# =========================
class User(AbstractUser):
    ROLE_CHOICES = (
        ('patient', 'Patient'),
        ('doctor', 'Doctor'),
        ('admin', 'Admin'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='patient')
    phone = models.CharField(max_length=15, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    profile_picture = models.ImageField(upload_to='profiles/', blank=True, null=True)
    specialization = models.CharField(max_length=100, blank=True, null=True)  # For doctors
    license_number = models.CharField(max_length=50, blank=True, null=True)  # For doctors
    is_verified = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"


# =========================
# Water Source Model
# =========================
class WaterSource(models.Model):
    SOURCE_CHOICES = (
        ('tap_water', 'Tap Water'),
        ('well_water', 'Well Water'),
        ('river_water', 'River Water'),
        ('lake_water', 'Lake Water'),
        ('groundwater', 'Groundwater'),
        ('rainwater', 'Rainwater'),
        ('bottled_water', 'Bottled Water'),
        ('other', 'Other'),
    )
    name = models.CharField(max_length=50, choices=SOURCE_CHOICES, unique=True)
    description = models.TextField()
    risk_level = models.CharField(max_length=10, choices=[('Low', 'Low'), ('Medium', 'Medium'), ('High', 'High')])

    def __str__(self):
        return self.name


# =========================
# Disease Model
# =========================
class Disease(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField()
    symptoms = models.TextField()  # Comma separated or bullet points
    prevention = models.TextField()
    treatment = models.TextField()
    transmission = models.TextField()
    icon = models.CharField(max_length=50, blank=True)
    severity = models.CharField(max_length=10, choices=[('Low', 'Low'), ('Medium', 'Medium'), ('High', 'High')], default='Medium')

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']


# =========================
# Patient Health Profile
# =========================
class PatientProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='patient_profile')
    age = models.IntegerField(blank=True, null=True)
    gender = models.CharField(max_length=10, choices=[('M', 'Male'), ('F', 'Female'), ('O', 'Other')], blank=True, null=True)
    blood_type = models.CharField(max_length=5, blank=True, null=True)
    medical_history = models.TextField(blank=True, null=True)
    allergies = models.TextField(blank=True, null=True)
    emergency_contact = models.CharField(max_length=15, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Profile of {self.user.username}"


# =========================
# Symptom Checker Assessment
# =========================
class Assessment(models.Model):
    RISK_CHOICES = (
        ('Low', 'Low Risk'),
        ('Medium', 'Medium Risk'),
        ('High', 'High Risk'),
    )

    patient = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='assessments')
    water_source = models.ForeignKey(WaterSource, on_delete=models.SET_NULL, null=True)
    symptoms = models.TextField()  # JSON or comma-separated
    other_symptoms = models.TextField(blank=True, null=True)
    duration_days = models.IntegerField(default=0)
    temperature = models.FloatField(blank=True, null=True)
    suspected_diseases = models.ManyToManyField(Disease, blank=True)
    risk_level = models.CharField(max_length=10, choices=RISK_CHOICES, default='Low')
    recommendation = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        if self.created_at:
            return f"Assessment - {self.patient.username} ({self.created_at.strftime('%Y-%m-%d')})"
        return f"Assessment - {self.patient.username}"

    class Meta:
        ordering = ['-created_at']


# =========================
# Doctor Consultation
# =========================
class Consultation(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('completed', 'Completed'),
    )

    patient = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='consultations')
    doctor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='doctor_consultations', limit_choices_to={'role': 'doctor'})
    assessment = models.ForeignKey(Assessment, on_delete=models.SET_NULL, null=True, blank=True)
    message_to_doctor = models.TextField(blank=True, null=True, help_text="Any additional information or questions for the doctor")
    doctor_notes = models.TextField(blank=True, null=True)
    prescription = models.TextField(blank=True, null=True)
    diagnosis = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    priority = models.CharField(max_length=10, choices=[('Low', 'Low'), ('Medium', 'Medium'), ('High', 'High')], default='Medium')
    requested_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(blank=True, null=True)

    def __str__(self):
        return f"Consultation - {self.patient.username} with Dr. {self.doctor.username if self.doctor else 'Unassigned'}"

    class Meta:
        ordering = ['-requested_at']


# =========================
# Assessment Result / Report
# =========================
class AssessmentResult(models.Model):
    RISK_CHOICES = (
        ('Low', 'Low'),
        ('Medium', 'Medium'),
        ('High', 'High'),
    )

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    assessment = models.ForeignKey(Assessment, on_delete=models.CASCADE, null=True, blank=True)
    symptoms = models.TextField()
    water_source = models.CharField(max_length=50)
    predicted_disease = models.CharField(max_length=100)
    risk_level = models.CharField(max_length=10, choices=RISK_CHOICES)
    report = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user} - {self.predicted_disease}"

    class Meta:
        ordering = ['-created_at']


# =========================
# User Activity / Dashboard Model
# =========================
class UserActivity(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    activity_type = models.CharField(max_length=100)  # e.g., 'assessment_created', 'consultation_requested'
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user} - {self.activity_type}"

    class Meta:
        ordering = ['-created_at']


# =========================
# Notification Model
# =========================
class Notification(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='notifications')
    title = models.CharField(max_length=200)
    message = models.TextField()
    notification_type = models.CharField(max_length=50)  # e.g., 'consultation', 'assessment', 'alert'
    related_object_id = models.IntegerField(blank=True, null=True)
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Notification for {self.user.username}"

    class Meta:
        ordering = ['-created_at']


# =========================
# Disease Report / Community Report
# =========================
class DiseaseReport(models.Model):
    DISEASE_STATUS_CHOICES = (
        ('dengue', 'Dengue'),
        ('cholera', 'Cholera'),
        ('typhoid', 'Typhoid'),
        ('malaria', 'Malaria'),
        ('yellow_fever', 'Yellow Fever'),
        ('other', 'Other'),
    )

    reporter = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='disease_reports')
    disease_type = models.CharField(max_length=50, choices=DISEASE_STATUS_CHOICES)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    latitude = models.FloatField(blank=True, null=True)
    longitude = models.FloatField(blank=True, null=True)
    description = models.TextField(help_text="Describe the disease situation in your area")
    photo = models.ImageField(upload_to='disease_reports/', blank=True, null=True, help_text="Upload a photo showing the disease spread or affected area")
    severity_level = models.CharField(max_length=10, choices=[('Low', 'Low'), ('Medium', 'Medium'), ('High', 'High')], default='Medium')
    affected_count = models.IntegerField(default=0, help_text="Approximate number of affected people")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_verified = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.disease_type.upper()} - {self.city}, {self.state} ({self.created_at.strftime('%Y-%m-%d')})"

    class Meta:
        ordering = ['-created_at']


# =========================
# Disease Statistics by Location
# =========================
class DiseaseStatistics(models.Model):
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    disease = models.CharField(max_length=50)
    report_count = models.IntegerField(default=0)
    affected_population = models.IntegerField(default=0)
    last_updated = models.DateTimeField(auto_now=True)
    severity_average = models.FloatField(default=0.0)

    def __str__(self):
        return f"{self.disease} in {self.city}, {self.state}"

    class Meta:
        unique_together = ('city', 'state', 'disease')
        ordering = ['-report_count']
        verbose_name_plural = "Disease Statistics"
