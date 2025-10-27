from django.core.management.base import BaseCommand
from portfolio.models import SocialMediaDesign
from django.core.files import File
import os
import shutil

class Command(BaseCommand):
    help = 'Populate social media designs with images from static folder'

    def handle(self, *args, **options):
        source_folder = 'e:/portfolio/PortfolioSubash/static/pictures/socialmedia/brand'
        temp_folder = 'media/social_media_temp'
        
        # Copy images to temp folder
        if os.path.exists(source_folder):
            os.makedirs(temp_folder, exist_ok=True)
            
            for filename in os.listdir(source_folder):
                if filename.lower().endswith(('.jpg', '.jpeg', '.png', '.gif')):
                    src = os.path.join(source_folder, filename)
                    dst = os.path.join(temp_folder, filename)
                    shutil.copy2(src, dst)
                    self.stdout.write(f'Copied: {filename}')
        
        # Get image files
        image_files = []
        if os.path.exists(temp_folder):
            for filename in os.listdir(temp_folder):
                if filename.lower().endswith(('.jpg', '.jpeg', '.png', '.gif')):
                    image_files.append(filename)
            image_files.sort()

        # Clear existing data
        SocialMediaDesign.objects.all().delete()
        self.stdout.write('Cleared existing social media designs')

        # Create designs for all images
        design_templates = [
            {'title': 'CG Design', 'description': 'Creative brand design', 'platform': 'Instagram'},
            {'title': 'Chocofun Campaign', 'description': 'Sweet brand promotion', 'platform': 'Facebook'},
            {'title': 'Festival Greeting', 'description': 'Traditional festival post', 'platform': 'Instagram'},
            {'title': 'Teej Celebration', 'description': 'Cultural festival design', 'platform': 'Facebook'},
            {'title': 'Thakali Restaurant', 'description': 'Food business promotion', 'platform': 'Instagram'},
            {'title': 'Pathao Service', 'description': 'Service promotion design', 'platform': 'Facebook'},
            {'title': 'Ice Cream Special', 'description': 'Product promotion post', 'platform': 'Instagram'},
            {'title': 'Namaste Classic', 'description': 'Brand identity design', 'platform': 'LinkedIn'},
            {'title': 'KTM Special', 'description': 'City promotion design', 'platform': 'Instagram'},
            {'title': 'Festival Wishes', 'description': 'Seasonal greeting post', 'platform': 'Facebook'},
        ]
        
        # Generate designs for all images
        platforms = ['Instagram', 'Facebook', 'LinkedIn', 'Twitter', 'YouTube']
        social_media_data = []
        
        for i in range(len(image_files)):
            if i < len(design_templates):
                social_media_data.append(design_templates[i])
            else:
                platform = platforms[i % len(platforms)]
                social_media_data.append({
                    'title': f'Social Media Design {i+1}',
                    'description': f'Creative {platform.lower()} design',
                    'platform': platform
                })

        # Create designs with images
        for i, data in enumerate(social_media_data):
            design = SocialMediaDesign.objects.create(**data)
            
            if i < len(image_files):
                image_path = os.path.join(temp_folder, image_files[i])
                try:
                    with open(image_path, 'rb') as img_file:
                        design.image.save(
                            image_files[i],
                            File(img_file),
                            save=True
                        )
                    self.stdout.write(f'Created: {design.title} with image {image_files[i]}')
                except Exception as e:
                    self.stdout.write(f'Created: {design.title} (error: {e})')
            else:
                self.stdout.write(f'Created: {design.title} (no image)')

        self.stdout.write(
            self.style.SUCCESS(f'Successfully populated {len(social_media_data)} social media designs')
        )