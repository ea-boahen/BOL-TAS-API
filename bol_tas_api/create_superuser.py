#!/usr/bin/env python
"""
Script to create a superuser for the BOL-TAS API
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'bol_tas_api.settings')
django.setup()

from tas_api.models import Usher

# Create superuser
email = 'admin@breadoflife.org'
password = 'admin123'
full_name = 'System Administrator'

if not Usher.objects.filter(email=email).exists():
    Usher.objects.create_superuser(
        email=email,
        full_name=full_name,
        password=password
    )
    print(f"Superuser created successfully!")
    print(f"Email: {email}")
    print(f"Password: {password}")
else:
    print(f"Superuser with email {email} already exists.")

