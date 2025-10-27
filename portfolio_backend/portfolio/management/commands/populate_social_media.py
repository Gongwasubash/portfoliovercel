from django.core.management.base import BaseCommand
from portfolio.models import SocialMediaDesign
from django.core.files import File
import os

class Command(BaseCommand):
    help = 'Populate social media designs with images from Google Drive folder'

    def add_arguments(self, parser):
        parser.add_argument(
            '--folder',
            type=str,
            help='Path to folder containing downloaded images',
            default='media/social_media_temp/'
        )

    def handle(self, *args, **options):
        folder_path = options['folder']
        
        # Social media designs with expected image names
        social_media_data = [
            {'title': 'Creative Instagram Post', 'description': 'Modern Instagram post design', 'platform': 'Instagram'},
            {'title': 'Facebook Cover Design', 'description': 'Professional Facebook cover', 'platform': 'Facebook'},
            {'title': 'LinkedIn Post', 'description': 'Corporate LinkedIn design', 'platform': 'LinkedIn'},
            {'title': 'Instagram Story', 'description': 'Engaging story template', 'platform': 'Instagram'},
            {'title': 'Twitter Header', 'description': 'Brand Twitter header', 'platform': 'Twitter'},
            {'title': 'YouTube Thumbnail', 'description': 'Eye-catching thumbnail', 'platform': 'YouTube'},
            {'title': 'Pinterest Pin', 'description': 'Vertical pin design', 'platform': 'Pinterest'},
            {'title': 'TikTok Cover', 'description': 'Trendy TikTok design', 'platform': 'TikTok'},
            {'title': 'Instagram Carousel', 'description': 'Multi-slide post design', 'platform': 'Instagram'},
            {'title': 'Facebook Ad', 'description': 'Promotional Facebook ad', 'platform': 'Facebook'},
        ]

        # Clear existing data
        SocialMediaDesign.objects.all().delete()
        self.stdout.write('Cleared existing social media designs')

        # Get all image files
        image_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.webp']
        image_files = []
        
        if os.path.exists(folder_path):
            for filename in os.listdir(folder_path):
                if any(filename.lower().endswith(ext) for ext in image_extensions):
                    image_files.append(filename)
            image_files.sort()  # Sort for consistent assignment
        
        # Create designs with or without images
        for i, data in enumerate(social_media_data):
            design = SocialMediaDesign.objects.create(**data)
            
            # Assign image if available
            if i < len(image_files) and os.path.exists(folder_path):
                image_path = os.path.join(folder_path, image_files[i])
                try:
                    with open(image_path, 'rb') as img_file:
                        design.image.save(
                            image_files[i],
                            File(img_file),
                            save=True
                        )
                    self.stdout.write(f'Created: {design.title} with image {image_files[i]}')
                except Exception as e:
                    self.stdout.write(f'Created: {design.title} (no image: {e})')
            else:
                self.stdout.write(f'Created: {design.title} (no image available)')

        self.stdout.write(
            self.style.SUCCESS(f'Successfully populated {len(social_media_data)} social media designs')
        )
        
        if not os.path.exists(folder_path):
            self.stdout.write(
                self.style.WARNING(f'\nTo add images:')
            )
            self.stdout.write('1. Download images from Google Drive')
            self.stdout.write(f'2. Create folder: {folder_path}')
            self.stdout.write('3. Place images in that folder')
            self.stdout.write('4. Run: python manage.py populate_social_media')