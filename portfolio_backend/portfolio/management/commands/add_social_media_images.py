from django.core.management.base import BaseCommand
from portfolio.models import SocialMediaDesign
from django.core.files import File
import os

class Command(BaseCommand):
    help = 'Add images to social media designs from a local folder'

    def add_arguments(self, parser):
        parser.add_argument(
            '--folder',
            type=str,
            help='Path to folder containing images',
            default='media/social_media_temp/'
        )

    def handle(self, *args, **options):
        folder_path = options['folder']
        
        if not os.path.exists(folder_path):
            self.stdout.write(
                self.style.ERROR(f'Folder {folder_path} does not exist')
            )
            self.stdout.write('Please:')
            self.stdout.write('1. Download images from Google Drive')
            self.stdout.write('2. Create folder: media/social_media_temp/')
            self.stdout.write('3. Place images in that folder')
            self.stdout.write('4. Run: python manage.py add_social_media_images')
            return

        # Get all image files from folder
        image_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.webp']
        image_files = []
        
        for filename in os.listdir(folder_path):
            if any(filename.lower().endswith(ext) for ext in image_extensions):
                image_files.append(filename)

        if not image_files:
            self.stdout.write(
                self.style.ERROR(f'No image files found in {folder_path}')
            )
            return

        # Get social media designs without images
        designs = SocialMediaDesign.objects.filter(image__isnull=True) | SocialMediaDesign.objects.filter(image='')
        
        if not designs.exists():
            self.stdout.write('All social media designs already have images')
            return

        # Assign images to designs
        for i, design in enumerate(designs):
            if i < len(image_files):
                image_path = os.path.join(folder_path, image_files[i])
                
                with open(image_path, 'rb') as img_file:
                    design.image.save(
                        image_files[i],
                        File(img_file),
                        save=True
                    )
                
                self.stdout.write(f'Added image {image_files[i]} to {design.title}')

        self.stdout.write(
            self.style.SUCCESS(f'Successfully added images to social media designs')
        )