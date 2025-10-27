import os
import sys
from pathlib import Path

# Add the project directory to Python path
BASE_DIR = Path(__file__).resolve().parent
sys.path.append(str(BASE_DIR))
sys.path.append(str(BASE_DIR / 'portfolio_backend'))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portfolio_backend.settings')

try:
    from django.core.wsgi import get_wsgi_application
    application = get_wsgi_application()
except Exception as e:
    print(f"WSGI Error: {e}")
    raise

# Vercel handler
app = application