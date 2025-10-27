from django.core.management.base import BaseCommand
from portfolio.models import Video
from django.core.files import File
import os
import shutil
import zipfile

class Command(BaseCommand):
    help = 'Populate videos from static video cover folder'

    def handle(self, *args, **options):
        source_folder = 'e:/portfolio/PortfolioSubash/static/video cover'
        temp_folder = 'media/videos_temp'
        
        # Create temp folder
        os.makedirs(temp_folder, exist_ok=True)
        
        # Extract zip file if exists
        zip_file = os.path.join(source_folder, 'Video -20251027T114015Z-1-001.zip')
        if os.path.exists(zip_file):
            try:
                with zipfile.ZipFile(zip_file, 'r') as zip_ref:
                    zip_ref.extractall(temp_folder)
                self.stdout.write('Extracted video zip file')
            except Exception as e:
                self.stdout.write(f'Error extracting zip: {e}')
        
        # Get video files
        video_extensions = ['.mp4', '.avi', '.mov', '.mkv', '.webm']
        video_files = []
        
        # Check temp folder for extracted videos
        for root, dirs, files in os.walk(temp_folder):
            for filename in files:
                if any(filename.lower().endswith(ext) for ext in video_extensions):
                    video_files.append(os.path.join(root, filename))
        
        # Clear existing videos
        Video.objects.all().delete()
        self.stdout.write('Cleared existing videos')
        
        # Video titles
        video_titles = [
            'Creative Video 1',
            'Motion Graphics Demo',
            'Brand Animation',
            'Product Showcase',
            'Logo Animation',
            'Social Media Video',
            'Promotional Content',
            'Event Highlights',
            'Corporate Video',
            'Creative Reel'
        ]
        
        # Create video entries
        for i, video_path in enumerate(video_files):
            title = video_titles[i] if i < len(video_titles) else f'Video {i+1}'
            filename = os.path.basename(video_path)
            
            try:
                video = Video.objects.create(title=title)
                
                with open(video_path, 'rb') as f:
                    video.video_file.save(filename, File(f), save=True)
                
                self.stdout.write(f'Created: {title} with video {filename}')
                
            except Exception as e:
                self.stdout.write(f'Error creating video {filename}: {e}')
        
        self.stdout.write(
            self.style.SUCCESS(f'Successfully populated {len(video_files)} videos')
        )
        
        if not video_files:
            self.stdout.write(
                self.style.WARNING('No video files found')
            )