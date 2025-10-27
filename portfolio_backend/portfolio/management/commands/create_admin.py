from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

class Command(BaseCommand):
    help = 'Create admin user for Vercel deployment'

    def handle(self, *args, **options):
        User = get_user_model()
        
        # Delete existing admin if exists
        User.objects.filter(username='admin').delete()
        
        # Create new admin
        admin_user = User.objects.create_superuser(
            username='admin',
            email='admin@portfolio.com',
            password='admin123'
        )
        
        self.stdout.write(
            self.style.SUCCESS(f'Admin user created successfully!')
        )
        self.stdout.write(f'Username: admin')
        self.stdout.write(f'Password: admin123')
        self.stdout.write(f'Email: admin@portfolio.com')