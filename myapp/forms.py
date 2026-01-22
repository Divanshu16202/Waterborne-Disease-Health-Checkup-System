from django import forms
from django.contrib.auth import get_user_model
from .models import Assessment, Consultation, PatientProfile, User, DiseaseReport

CustomUser = get_user_model()


# =========================
# User Registration & Login Forms
# =========================
class UserRegistrationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    password_confirm = forms.CharField(widget=forms.PasswordInput, label="Confirm Password")
    
    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'first_name', 'last_name', 'phone', 'address', 'role']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Username'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'First Name'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Last Name'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Phone Number'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Address', 'rows': 3}),
            'role': forms.Select(attrs={'class': 'form-control'}),
        }
    
    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        password_confirm = cleaned_data.get("password_confirm")
        
        if password and password_confirm and password != password_confirm:
            raise forms.ValidationError("Passwords do not match!")
        return cleaned_data
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password'])
        if commit:
            user.save()
        return user


class DoctorRegistrationForm(UserRegistrationForm):
    class Meta(UserRegistrationForm.Meta):
        fields = UserRegistrationForm.Meta.fields + ['specialization', 'license_number']
        widgets = {
            **UserRegistrationForm.Meta.widgets,
            'specialization': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Specialization'}),
            'license_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Medical License Number'}),
        }


# =========================
# Patient Profile Form
# =========================
class PatientProfileForm(forms.ModelForm):
    class Meta:
        model = PatientProfile
        fields = ['age', 'gender', 'blood_type', 'medical_history', 'allergies', 'emergency_contact']
        widgets = {
            'age': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Age'}),
            'gender': forms.Select(attrs={'class': 'form-control'}),
            'blood_type': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Blood Type (e.g., O+)'}),
            'medical_history': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Any previous medical conditions', 'rows': 3}),
            'allergies': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Known allergies', 'rows': 3}),
            'emergency_contact': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Emergency Contact Number'}),
        }


# =========================
# Assessment Form (Symptom Checker)
# =========================
class AssessmentForm(forms.ModelForm):
    symptoms_list = forms.MultipleChoiceField(
        required=True,
        widget=forms.CheckboxSelectMultiple,
        choices=[
            ('fever', 'Fever'),
            ('diarrhea', 'Diarrhea'),
            ('vomiting', 'Vomiting'),
            ('nausea', 'Nausea'),
            ('abdominal_pain', 'Abdominal Pain'),
            ('headache', 'Headache'),
            ('muscle_pain', 'Muscle Pain'),
            ('weakness', 'Weakness'),
            ('rash', 'Rash'),
            ('loss_of_appetite', 'Loss of Appetite'),
            ('blood_in_stool', 'Blood in Stool'),
            ('dehydration', 'Dehydration'),
        ],
        label="Select Symptoms"
    )
    
    class Meta:
        model = Assessment
        fields = ['water_source', 'duration_days', 'temperature']
        widgets = {
            'water_source': forms.Select(attrs={
                'class': 'form-control',
                'style': 'font-size: 16px; padding: 10px;'
            }),
            'duration_days': forms.NumberInput(attrs={
                'class': 'form-control', 
                'placeholder': 'Duration (days)',
                'min': '1'
            }),
            'temperature': forms.NumberInput(attrs={
                'class': 'form-control', 
                'placeholder': 'Body Temperature (°C)', 
                'step': 0.1,
                'min': '35',
                'max': '45'
            }),
        }
    
    other_symptoms = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Any other symptoms', 'rows': 3}),
        label="Other Symptoms"
    )
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Populate water source choices with descriptions
        from .models import WaterSource
        water_sources = WaterSource.objects.all()
        self.fields['water_source'].queryset = water_sources
        self.fields['water_source'].empty_label = "-- Select Water Source --"
        
        if self.instance.pk:
            self.fields['symptoms_list'].initial = self.instance.symptoms.split(',')


# =========================
# Consultation Request Form
# =========================
class ConsultationForm(forms.ModelForm):
    class Meta:
        model = Consultation
        fields = ['assessment', 'message_to_doctor']
        widgets = {
            'assessment': forms.Select(attrs={'class': 'form-control'}),
            'message_to_doctor': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Tell the doctor about your concerns or ask any questions...', 'rows': 4}),
        }
    
    def __init__(self, user, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['assessment'].queryset = Assessment.objects.filter(patient=user)


# =========================
# Doctor Consultation Response Form
# =========================
class ConsultationResponseForm(forms.ModelForm):
    class Meta:
        model = Consultation
        fields = ['doctor_notes', 'diagnosis', 'prescription', 'status']
        widgets = {
            'doctor_notes': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Your observations and notes', 'rows': 4}),
            'diagnosis': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Diagnosis', 'rows': 3}),
            'prescription': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Prescription and treatment recommendations', 'rows': 4}),
            'status': forms.Select(attrs={'class': 'form-control'}),
        }


# =========================
# User Profile Update Form
# =========================
class UserProfileForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ['first_name', 'last_name', 'email', 'phone', 'address', 'specialization', 'license_number', 'profile_picture']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'specialization': forms.TextInput(attrs={'class': 'form-control'}),
            'license_number': forms.TextInput(attrs={'class': 'form-control'}),
            'profile_picture': forms.FileInput(attrs={'class': 'form-control'}),
        }


# =========================
# Disease Report Form
# =========================
class DiseaseReportForm(forms.ModelForm):
    class Meta:
        model = DiseaseReport
        fields = ['disease_type', 'city', 'state', 'latitude', 'longitude', 'description', 'photo', 'severity_level', 'affected_count']
        widgets = {
            'disease_type': forms.Select(attrs={'class': 'form-control'}),
            'city': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter city name'}),
            'state': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter state/province name'}),
            'latitude': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Latitude (optional)', 'step': '0.000001'}),
            'longitude': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Longitude (optional)', 'step': '0.000001'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'Describe the disease situation in your area'}),
            'photo': forms.FileInput(attrs={'class': 'form-control', 'accept': 'image/*'}),
            'severity_level': forms.Select(attrs={'class': 'form-control'}),
            'affected_count': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Approximate number of affected people'}),
        }
