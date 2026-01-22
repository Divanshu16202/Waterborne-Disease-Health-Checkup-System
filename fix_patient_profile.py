#!/usr/bin/env python
"""Fix missing PatientProfile for test users"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Unit1.settings')
django.setup()

from django.contrib.auth import get_user_model
from myapp.models import PatientProfile

User = get_user_model()

# Get patient1 user
try:
    patient = User.objects.get(username='patient1')
    
    # Check if profile exists
    try:
        profile = PatientProfile.objects.get(user=patient)
        print('✓ PatientProfile already exists for patient1')
    except PatientProfile.DoesNotExist:
        # Create PatientProfile if it doesn't exist
        profile = PatientProfile.objects.create(user=patient)
        print('✓ Created PatientProfile for patient1')
    
    # Verify it was created
    profile = PatientProfile.objects.get(user=patient)
    print(f'PatientProfile ID: {profile.id}')
    print(f'User: {profile.user.username}')
    print(f'\n✅ All set! patient1 can now access the patient dashboard.')
    
except User.DoesNotExist:
    print('❌ patient1 user not found!')
