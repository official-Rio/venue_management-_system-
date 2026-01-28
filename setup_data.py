#!/usr/bin/env python
"""
Script to create superuser and test data
"""
import os
import django
from django.core.management import call_command
from datetime import datetime, timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from django.contrib.auth.models import User
from venues.models import Venue
from bookings.models import Booking
from accounts.models import Profile

# Create superuser
print("Creating superuser...")
if not User.objects.filter(username='admin').exists():
    admin_user = User.objects.create_superuser(
        username='admin',
        email='admin@venuemgmt.com',
        password='admin123'
    )
    print(f"✓ Superuser created: admin / admin123")
else:
    admin_user = User.objects.get(username='admin')
    print("✓ Superuser already exists")

# Create test user
print("\nCreating test users...")
if not User.objects.filter(username='testuser').exists():
    test_user = User.objects.create_user(
        username='testuser',
        email='testuser@example.com',
        password='test123456'
    )
    Profile.objects.create(
        user=test_user,
        phone_number='1234567890'
    )
    print(f"✓ Test user created: testuser / test123456")
else:
    print("✓ Test user already exists")

# Create test venues
print("\nCreating test venues...")
now = datetime.now()

venues_data = [
    {
        'name': 'Grand Ballroom',
        'description': 'Elegant ballroom with crystal chandeliers, capacity for 500 guests. Perfect for weddings and formal events.',
        'location': '123 Main Street, Downtown',
        'price': 5000.00,
        'available_from': now,
        'available_to': now + timedelta(days=365),
    },
    {
        'name': 'Garden Pavilion',
        'description': 'Beautiful outdoor venue surrounded by gardens. Ideal for intimate gatherings and outdoor ceremonies.',
        'location': '456 Oak Avenue, Suburbs',
        'price': 2500.00,
        'available_from': now,
        'available_to': now + timedelta(days=365),
    },
    {
        'name': 'Downtown Conference Hall',
        'description': 'Modern conference hall with state-of-the-art AV equipment. Great for corporate events and seminars.',
        'location': '789 Business Plaza, City Center',
        'price': 3500.00,
        'available_from': now,
        'available_to': now + timedelta(days=365),
    },
    {
        'name': 'Rooftop Terrace',
        'description': 'Stunning rooftop venue with city views. Perfect for cocktail parties, small weddings, and networking events.',
        'location': '321 Sky Tower, 50th Floor',
        'price': 4000.00,
        'available_from': now,
        'available_to': now + timedelta(days=365),
    },
    {
        'name': 'Community Center',
        'description': 'Spacious community center with multiple rooms. Suitable for any event from workshops to celebrations.',
        'location': '654 Community Road, Residential Area',
        'price': 1500.00,
        'available_from': now,
        'available_to': now + timedelta(days=365),
    },
]

created_count = 0
for venue_data in venues_data:
    if not Venue.objects.filter(name=venue_data['name']).exists():
        Venue.objects.create(**venue_data)
        created_count += 1

print(f"✓ Created {created_count} venues")

print("\n" + "="*50)
print("✅ Setup Complete!")
print("="*50)
print("\n📋 Test Credentials:")
print("   Admin User: admin / admin123")
print("   Test User:  testuser / test123456")
print("\n🎯 Quick Start:")
print("   1. Run: python manage.py runserver")
print("   2. Visit: http://127.0.0.1:8000/")
print("   3. Register or login with credentials above")
print("   4. Admin panel: http://127.0.0.1:8000/admin/")
print("\n")
