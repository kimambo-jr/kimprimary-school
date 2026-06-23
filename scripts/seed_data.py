#!/usr/bin/env python
"""Seed the database with initial data."""
import os
import sys
import django
from datetime import date, timedelta
from django.utils import timezone

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth.models import User
from apps.common.models import *

def run():
    print("Creating superuser...")
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser('admin', 'admin@kimprimary.sch.ke', 'admin123')
        print("  Superuser created: admin / admin123")
    
    print("Creating site settings...")
    SiteSetting.objects.get_or_create(pk=1, defaults={
        'site_name': 'Kim Primary School',
        'tagline': 'Excellence in Education',
        'email': 'info@kimprimary.sch.ke',
        'phone': '+254700000000',
        'address': '123 Kim Avenue, Nairobi',
        'city': 'Nairobi',
        'about_us': 'Kim Primary School is dedicated to providing quality education that nurtures the holistic development of every child.',
        'vision': 'To be a leading primary school producing confident, responsible, and innovative global citizens.',
        'mission': 'To provide quality, inclusive education that empowers learners to achieve their full potential.',
        'core_values': 'Excellence,Integrity,Respect,Creativity,Teamwork,Perseverance',
        'working_hours': 'Mon - Fri: 7:30 AM - 4:30 PM',
    })
    
    print("Creating departments...")
    depts = ['Mathematics', 'Languages', 'Science', 'Social Studies', 'Creative Arts', 'Physical Education', 'ICT']
    for name in depts:
        Department.objects.get_or_create(name=name, code=name[:3].upper())
    
    print("Creating teachers...")
    teachers_data = [
        ('T001', 'Jane', 'Wanjiku', 'jane@kimprimary.sch.ke', '+254722000001', 'F', 'B.Ed Mathematics', 'Mathematics'),
        ('T002', 'John', 'Kamau', 'john@kimprimary.sch.ke', '+254722000002', 'M', 'B.Ed English', 'Languages'),
        ('T003', 'Mary', 'Atieno', 'mary@kimprimary.sch.ke', '+254722000003', 'F', 'B.Sc Biology', 'Science'),
        ('T004', 'Peter', 'Mwangi', 'peter@kimprimary.sch.ke', '+254722000004', 'M', 'B.Ed History', 'Social Studies'),
        ('T005', 'Grace', 'Nyambura', 'grace@kimprimary.sch.ke', '+254722000005', 'F', 'B.Ed Arts', 'Creative Arts'),
        ('T006', 'David', 'Ochieng', 'david@kimprimary.sch.ke', '+254722000006', 'M', 'B.Ed Physical Education', 'Physical Education'),
    ]
    for emp_no, first, last, email, phone, gender, qual, dept_name in teachers_data:
        dept = Department.objects.filter(name=dept_name).first()
        Teacher.objects.get_or_create(employee_number=emp_no, defaults={
            'first_name': first, 'last_name': last, 'email': email, 'phone': phone,
            'gender': gender, 'date_of_birth': date(1985, 1, 1), 'qualification': qual,
            'department': dept, 'date_joined': date(2020, 1, 1), 'is_active': True,
        })
    print(f"  Created {len(teachers_data)} teachers")

    print("Creating classes...")
    classes_data = [
        ('Grade 1', 'G1', 'Morning', 40), ('Grade 2', 'G2', 'Morning', 40),
        ('Grade 3', 'G3', 'Morning', 40), ('Grade 4', 'G4', 'Morning', 40),
        ('Grade 5', 'G5', 'Morning', 40), ('Grade 6', 'G6', 'Morning', 40),
    ]
    for name, code, section, cap in classes_data:
        Class.objects.get_or_create(name=name, code=code, defaults={'section': section, 'capacity': cap, 'is_active': True})

    print("Creating students...")
    for i in range(1, 21):
        adm_no = f'KIM/{2026}/{i:04d}'
        Student.objects.get_or_create(admission_number=adm_no, defaults={
            'first_name': f'Student{i}', 'last_name': f'Test',
            'gender': 'M' if i % 2 == 0 else 'F',
            'date_of_birth': date(2015, 1, 1) + timedelta(days=i*30),
            'parent_name': f'Parent {i}', 'parent_phone': f'+254722{i:06d}',
            'parent_email': f'parent{i}@email.com', 'status': 'active',
        })

    print("Creating news categories...")
    cat_names = ['Academic', 'Sports', 'Events', 'Announcements']
    for name in cat_names:
        NewsCategory.objects.get_or_create(name=name)

    print("Creating sample news...")
    category = NewsCategory.objects.first()
    for i in range(3):
        News.objects.get_or_create(
            title=f'Sample News Article {i+1}',
            defaults={
                'content': f'<p>This is sample news article {i+1}. Kim Primary School continues to excel in academic and co-curricular activities. Our dedicated teachers and staff work tirelessly to ensure every student achieves their full potential.</p><p>We believe in holistic education that nurtures not just academic excellence but also character development, creativity, and leadership skills.</p>',
                'category': category, 'is_published': True, 'is_featured': True,
            }
        )

    print("Creating sample events...")
    Event.objects.get_or_create(
        title='Annual Sports Day',
        defaults={
            'description': '<p>Join us for our annual sports day featuring athletics, ball games, and team activities.</p>',
            'venue': 'School Playground', 'start_date': timezone.now() + timedelta(days=30),
            'end_date': timezone.now() + timedelta(days=30, hours=5), 'is_published': True, 'is_featured': True,
        }
    )
    Event.objects.get_or_create(
        title='Parent-Teacher Conference',
        defaults={
            'description': '<p>Meet with teachers to discuss your child\'s academic progress.</p>',
            'venue': 'School Hall', 'start_date': timezone.now() + timedelta(days=14),
            'end_date': timezone.now() + timedelta(days=14, hours=4), 'is_published': True,
        }
    )

    print("Creating testimonials...")
    Testimonial.objects.get_or_create(
        name='Sarah Johnson',
        defaults={
            'role': 'Parent', 'content': 'Kim Primary School has been wonderful for my child. The teachers are dedicated and the learning environment is exceptional.',
            'rating': 5, 'is_published': True, 'is_featured': True,
        }
    )
    Testimonial.objects.get_or_create(
        name='Michael Omondi',
        defaults={
            'role': 'Parent', 'content': 'We are so grateful for the quality education and character development our children receive at Kim Primary.',
            'rating': 5, 'is_published': True, 'is_featured': True,
        }
    )

    print("Seed data created successfully!")
    print(f"  - 1 Superuser (admin/admin123)")
    print(f"  - 1 Site Setting")
    print(f"  - {Department.objects.count()} Departments")
    print(f"  - {Teacher.objects.count()} Teachers")
    print(f"  - {Class.objects.count()} Classes")
    print(f"  - {Student.objects.count()} Students")
    print(f"  - {News.objects.count()} News Articles")
    print(f"  - {Event.objects.count()} Events")
    print(f"  - {Testimonial.objects.count()} Testimonials")

if __name__ == '__main__':
    run()
