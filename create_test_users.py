#!/usr/bin/env python
"""Create test users for login testing"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Unit1.settings')
django.setup()

from django.contrib.auth import get_user_model

User = get_user_model()

# Create test users
test_accounts = [
    {'username': 'patient1', 'password': 'test@1234', 'role': 'patient', 'first_name': 'John', 'email': 'patient1@test.com'},
    {'username': 'doctor1', 'password': 'test@1234', 'role': 'doctor', 'first_name': 'Jane', 'email': 'doctor1@test.com'},
    {'username': 'admin', 'password': 'test@1234', 'role': 'admin', 'first_name': 'Admin', 'email': 'admin@test.com'},
]

for account in test_accounts:
    password = account.pop('password')
    if User.objects.filter(username=account['username']).exists():
        print(f"⚠ {account['username']} already exists, skipping...")
        continue
    user = User.objects.create_user(**account)
    user.set_password(password)
    user.save()
    print(f"✓ Created {account['username']} ({account['role']})")

print(f"\nTotal users: {User.objects.count()}")
print("Users created:")
for user in User.objects.all():
    print(f"  - {user.username} ({user.role})")
