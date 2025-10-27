from django.core.management.base import BaseCommand
from portfolio.models import Video
from django.core.files.base import ContentFile
import os

class Command(BaseCommand):
    help = 'Create sample video entries for demonstration'

    def handle(self, *args, **options):
        # Clear existing videos
        Video.objects.all().delete()
        self.stdout.write('Cleared existing videos')
        
        # Sample video data
        video_data = [
            'Motion Graphics Demo',
            'Brand Animation',
            'Product Showcase',
            'Logo Animation',
            'Social Media Video',
            'Promotional Video',
            'Event Highlights',
            'Corporate Video',
            'Creative Reel',
            'Video Advertisement'
        ]
        
        # Create sample video entries
        for i, title in enumerate(video_data):
            try:
                video = Video.objects.create(title=title)
                self.stdout.write(f'Created: {title}')
            except Exception as e:
                self.stdout.write(f'Error creating {title}: {e}')
        
        self.stdout.write(
            self.style.SUCCESS(f'Successfully created {len(video_data)} sample video entries')
        )
        self.stdout.write(
            self.style.WARNING('Note: These are sample entries without actual video files')
        )
        self.stdout.write('To add real videos:')
        self.stdout.write('1. Download videos from Google Drive')
        self.stdout.write('2. Place them in: media/videos_temp/')
        self.stdout.write('3. Run: python manage.py populate_videos')