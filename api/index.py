import os
import sys

# Add the portfolio_backend directory to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'portfolio_backend'))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portfolio_backend.settings')

from django.core.wsgi import get_wsgi_application

# Initialize Django
application = get_wsgi_application()

# Create admin user after first request
def create_admin():
    try:
        import django
        from django.core.management import execute_from_command_line
        from django.contrib.auth.models import User
        
        # Ensure migrations are run
        execute_from_command_line(['manage.py', 'migrate', '--run-syncdb'])
        
        # Create admin if doesn't exist
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
            print('Admin created successfully')
    except Exception as e:
        print(f'Admin creation failed: {e}')

# Run admin creation
create_admin()

# Vercel handler
app = application