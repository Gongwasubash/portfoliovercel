import os
import sys

# Add the portfolio_backend directory to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'portfolio_backend'))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portfolio_backend.settings')

from django.core.wsgi import get_wsgi_application

# Initialize Django
application = get_wsgi_application()

# Initialize database and create admin
def init_db():
    import os
    import django
    from django.core.management import call_command
    from django.contrib.auth.models import User
    
    try:
        # Run migrations
        call_command('migrate', verbosity=0, interactive=False)
        
        # Create admin user if doesn't exist
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
            print('Admin user created')
            
        # Populate data
        try:
            call_command('populate_from_static', verbosity=0)
            call_command('populate_videos_from_static', verbosity=0)
            print('Data populated')
        except:
            pass
            
    except Exception as e:
        print(f'Init error: {e}')

# Initialize on import
init_db()

# Vercel handler
app = application