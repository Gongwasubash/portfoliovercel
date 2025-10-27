import os
import sys

# Add the portfolio_backend directory to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'portfolio_backend'))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portfolio_backend.settings')

from django.core.wsgi import get_wsgi_application

# Initialize Django
application = get_wsgi_application()

# Simple admin creation
try:
    from django.contrib.auth.models import User
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
except:
    pass

# Vercel handler
app = application