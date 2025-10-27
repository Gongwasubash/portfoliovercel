import os
import sys

# Add the portfolio_backend directory to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'portfolio_backend'))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portfolio_backend.settings')

from django.core.wsgi import get_wsgi_application

# Initialize Django
application = get_wsgi_application()

# Setup database and create admin user
try:
    import django
    from django.core.management import execute_from_command_line
    from django.contrib.auth import get_user_model
    
    # Run migrations
    execute_from_command_line(['manage.py', 'migrate', '--run-syncdb'])
    
    # Create admin user
    User = get_user_model()
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser('admin', 'admin@portfolio.com', 'admin123')
        print("Admin user created successfully")
except Exception as e:
    print(f"Setup error: {e}")
    pass

# Vercel handler
app = application