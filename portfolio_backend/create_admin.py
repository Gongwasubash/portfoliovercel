#!/usr/bin/env python
import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portfolio_backend.settings')
django.setup()

from django.contrib.auth import get_user_model

def create_admin():
    User = get_user_model()
    
    # Delete existing admin
    User.objects.filter(username='admin').delete()
    
    # Create new admin
    admin_user = User.objects.create_superuser(
        username='admin',
        email='admin@portfolio.com',
        password='admin123'
    )
    
    print('Admin user created successfully!')
    print('Username: admin')
    print('Password: admin123')

if __name__ == '__main__':
    create_admin()