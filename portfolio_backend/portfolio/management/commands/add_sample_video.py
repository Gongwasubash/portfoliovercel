from django.core.management.base import BaseCommand
from portfolio.models import Video

class Command(BaseCommand):
    help = 'Add a sample video entry with Google Drive reference'

    def handle(self, *args, **options):
        # Create video entry
        video = Video.objects.create(
            title='Sample Video from Google Drive'
        )
        
        self.stdout.write(f'Created video entry: {video.title}')
        self.stdout.write('To add the actual video file:')
        self.stdout.write('1. Download from: https://drive.google.com/file/d/1gzPPiNVA859lGaX3pLmIyAXhTvRgtfQY/view?usp=drive_link')
        self.stdout.write('2. Go to Django admin: /admin/portfolio/video/')
        self.stdout.write('3. Edit the video entry and upload the downloaded file')
        
        self.stdout.write(
            self.style.SUCCESS('Video entry created successfully')
        )