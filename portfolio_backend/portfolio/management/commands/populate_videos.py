from django.core.management.base import BaseCommand
from portfolio.models import Video
from django.core.files import File
import os
import shutil

class Command(BaseCommand):
    help = 'Populate videos from downloaded folder'

    def add_arguments(self, parser):
        parser.add_argument(
            '--folder',
            type=str,
            help='Path to folder containing downloaded videos',
            default='media/videos_temp/'
        )

    def handle(self, *args, **options):
        source_folder = options['folder']
        videos_folder = 'media/videos'
        thumbnails_folder = 'media/thumbnails'
        
        # Create folders
        os.makedirs(videos_folder, exist_ok=True)
        os.makedirs(thumbnails_folder, exist_ok=True)
        os.makedirs(source_folder, exist_ok=True)
        
        # Get video files
        video_extensions = ['.mp4', '.avi', '.mov', '.mkv', '.webm']
        video_files = []
        
        if os.path.exists(source_folder):
            for filename in os.listdir(source_folder):
                if any(filename.lower().endswith(ext) for ext in video_extensions):
                    video_files.append(filename)
            video_files.sort()
        
        # Clear existing videos
        Video.objects.all().delete()
        self.stdout.write('Cleared existing videos')
        
        # Video titles based on common video types
        video_titles = [
            'Motion Graphics Demo',
            'Brand Animation',
            'Product Showcase',
            'Logo Animation',
            'Social Media Video',
            'Promotional Video',
            'Event Highlights',
            'Corporate Video',
            'Creative Reel',
            'Video Advertisement',
            'Animation Showcase',
            'Design Process',
            'Client Project',
            'Video Portfolio',
            'Creative Work'
        ]
        
        # Create video entries
        for i, video_file in enumerate(video_files):
            title = video_titles[i] if i < len(video_titles) else f'Video {i+1}'
            
            try:
                # Create video object
                video = Video.objects.create(title=title)
                
                # Copy video file
                src_video = os.path.join(source_folder, video_file)
                with open(src_video, 'rb') as f:
                    video.video_file.save(video_file, File(f), save=False)
                
                # Create a simple thumbnail (you can replace this with actual thumbnail generation)
                # For now, we'll use a placeholder or the first frame
                thumbnail_name = f"{os.path.splitext(video_file)[0]}_thumb.jpg"
                
                # Save the video
                video.save()
                
                self.stdout.write(f'Created: {title} with video {video_file}')
                
            except Exception as e:
                self.stdout.write(f'Error creating video {video_file}: {e}')
        
        self.stdout.write(
            self.style.SUCCESS(f'Successfully populated {len(video_files)} videos')
        )
        
        if not video_files:
            self.stdout.write(
                self.style.WARNING(f'No videos found in {source_folder}')
            )
            self.stdout.write('To add videos:')
            self.stdout.write('1. Download videos from Google Drive')
            self.stdout.write(f'2. Place them in: {source_folder}')
            self.stdout.write('3. Run: python manage.py populate_videos')