import os
import sys

# Add the portfolio_backend directory to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'portfolio_backend'))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portfolio_backend.settings')

from django.core.wsgi import get_wsgi_application

# Initialize Django
application = get_wsgi_application()

# Create admin user on first request
def create_admin_if_needed():
    try:
        from django.contrib.auth import get_user_model
        User = get_user_model()
        if not User.objects.filter(is_superuser=True).exists():
            User.objects.create_superuser('admin', 'admin@portfolio.com', 'admin123')
            print("Admin created")
    except:
        pass

# Call admin creation
create_admin_if_needed()

# Vercel handler
app = application