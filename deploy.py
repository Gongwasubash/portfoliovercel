#!/usr/bin/env python
import os
import shutil
import subprocess

def prepare_deployment():
    print("Preparing Django project for Vercel deployment...")
    
    # Change to backend directory
    os.chdir('portfolio_backend')
    
    # Collect static files
    print("Collecting static files...")
    subprocess.run(['python', 'manage.py', 'collectstatic', '--noinput'])
    
    # Run migrations
    print("Running migrations...")
    subprocess.run(['python', 'manage.py', 'migrate'])
    
    # Create superuser
    print("Creating superuser...")
    subprocess.run(['python', 'manage.py', 'shell', '-c', 
                   "from django.contrib.auth import get_user_model; User = get_user_model(); User.objects.filter(username='admin').exists() or User.objects.create_superuser('admin', 'admin@example.com', 'admin123')"])
    
    # Populate data
    print("Populating social media data...")
    subprocess.run(['python', 'manage.py', 'populate_from_static'])
    
    print("Populating video data...")
    subprocess.run(['python', 'manage.py', 'populate_videos_from_static'])
    
    print("Deployment preparation complete!")
    print("Now run: vercel --prod")

if __name__ == "__main__":
    prepare_deployment()