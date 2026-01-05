#!/usr/bin/env python
"""
Script to populate sample data for testing the BOL-TAS API
"""
import os
import django
from datetime import datetime, timedelta
import random

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'bol_tas_api.settings')
django.setup()

from tas_api.models import Teen, Usher, Attendance
from django.utils import timezone

# Sample data
teen_names = [
    ('Kofi Mensah', 'kofi.mensah@example.com', '0241234567', 'Mrs. Mensah', '0244567890'),
    ('Ama Serwaa', 'ama.serwaa@example.com', '0551234567', 'Mr. Serwaa', '0554567890'),
    ('Kwame Asante', 'kwame.asante@example.com', '0201234567', 'Mrs. Asante', '0204567890'),
    ('Abena Osei', 'abena.osei@example.com', '0271234567', 'Mr. Osei', '0274567890'),
    ('Yaw Boateng', 'yaw.boateng@example.com', '0261234567', 'Mrs. Boateng', '0264567890'),
    ('Akua Owusu', 'akua.owusu@example.com', '0231234567', 'Mr. Owusu', '0234567890'),
    ('Kojo Adjei', 'kojo.adjei@example.com', '0501234567', 'Mrs. Adjei', '0504567890'),
    ('Efua Darko', 'efua.darko@example.com', '0281234567', 'Mr. Darko', '0284567890'),
    ('Kwabena Frimpong', 'kwabena.frimpong@example.com', '0541234567', 'Mrs. Frimpong', '0544567890'),
    ('Adwoa Agyeman', 'adwoa.agyeman@example.com', '0211234567', 'Mr. Agyeman', '0214567890'),
]

areas = ['Dansoman', 'Kaneshie', 'Mamprobi', 'Korle Bu', 'Other']
education_levels = ['JHS', 'SHS', 'Graduate']

print("Creating sample teens...")
teens = []
for i, (name, email, phone, parent_name, parent_phone) in enumerate(teen_names):
    if not Teen.objects.filter(email=email).exists():
        teen = Teen.objects.create(
            full_name=name,
            email=email,
            phone=phone,
            parent_name=parent_name,
            parent_phone=parent_phone,
            area=random.choice(areas),
            education_level=random.choice(education_levels)
        )
        teens.append(teen)
        print(f"Created teen: {name} (BOL-Key: {teen.bol_key})")
    else:
        teen = Teen.objects.get(email=email)
        teens.append(teen)
        print(f"Teen already exists: {name}")

# Create sample ushers
print("\nCreating sample ushers...")
ushers_data = [
    ('usher1@breadoflife.org', 'John Usher', 'usher', 'usher123'),
    ('usher2@breadoflife.org', 'Mary Usher', 'usher', 'usher123'),
]

ushers = []
for email, full_name, role, password in ushers_data:
    if not Usher.objects.filter(email=email).exists():
        usher = Usher.objects.create_user(
            email=email,
            full_name=full_name,
            password=password,
            role=role
        )
        ushers.append(usher)
        print(f"Created usher: {full_name} ({email})")
    else:
        usher = Usher.objects.get(email=email)
        ushers.append(usher)
        print(f"Usher already exists: {full_name}")

# Create sample attendance records
print("\nCreating sample attendance records...")
today = timezone.now().date()

# Create attendance for the last 4 weeks
for week in range(4):
    attendance_date = today - timedelta(weeks=week)
    
    # Randomly select 60-80% of teens to attend each week
    attending_teens = random.sample(teens, k=random.randint(6, 8))
    
    for teen in attending_teens:
        usher = random.choice(ushers)
        
        # Check if attendance already exists
        if not Attendance.objects.filter(teen=teen, date=attendance_date, service_type='Sunday Service').exists():
            Attendance.objects.create(
                teen=teen,
                usher=usher,
                service_type='Sunday Service',
                check_in_method=random.choice(['qr_code', 'bol_key', 'manual']),
                date=attendance_date
            )
            print(f"Created attendance: {teen.full_name} on {attendance_date}")

print("\n✅ Sample data population complete!")
print(f"\nTotal Teens: {Teen.objects.count()}")
print(f"Total Ushers: {Usher.objects.count()}")
print(f"Total Attendance Records: {Attendance.objects.count()}")

