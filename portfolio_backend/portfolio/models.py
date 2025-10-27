from django.db import models
from django.utils import timezone

class Project(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='projects/')
    category = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

class Video(models.Model):
    title = models.CharField(max_length=200)
    video_file = models.FileField(upload_to='videos/')
    thumbnail = models.ImageField(upload_to='thumbnails/')
    created_at = models.DateTimeField(auto_now_add=True)

class Contact(models.Model):
    name = models.CharField(max_length=100, default='')
    email = models.EmailField(default='')
    phone = models.CharField(max_length=20, default='', blank=True)
    message = models.TextField(default='')
    created_at = models.DateTimeField(auto_now_add=True)

class SocialMediaDesign(models.Model):
    title = models.CharField(max_length=200, default='')
    description = models.TextField(default='')
    image = models.ImageField(upload_to='social_media/', blank=True, null=True)
    platform = models.CharField(max_length=50, default='')  # Instagram, Facebook, etc.
    created_at = models.DateTimeField(auto_now_add=True)

class PrintDesign(models.Model):
    title = models.CharField(max_length=200, default='')
    description = models.TextField(default='')
    image = models.ImageField(upload_to='print_designs/', blank=True, null=True)
    category = models.CharField(max_length=50, default='')  # Packaging, Label, Brochure, etc.
    created_at = models.DateTimeField(auto_now_add=True)

class Order(models.Model):
    PAYMENT_STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('paid', 'Paid'),
        ('failed', 'Failed'),
        ('refunded', 'Refunded'),
        ('cancelled', 'Cancelled'),
    ]
    
    PAYMENT_METHOD_CHOICES = [
        ('khalti', 'Khalti'),
        ('esewa', 'eSewa'),
        ('stripe', 'Stripe'),
        ('bank_transfer', 'Bank Transfer'),
        ('cash', 'Cash'),
        ('none', 'No Payment'),
    ]
    
    # Order Information
    order_id = models.CharField(max_length=20, unique=True, blank=True)
    service_name = models.CharField(max_length=100)
    price = models.CharField(max_length=50)
    price_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    
    # Customer Information
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    project_details = models.TextField()
    
    # Payment Information
    payment_status = models.CharField(max_length=20, choices=PAYMENT_STATUS_CHOICES, default='pending')
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHOD_CHOICES, default='none')
    payment_gateway_response = models.JSONField(blank=True, null=True)
    transaction_id = models.CharField(max_length=100, blank=True, null=True)
    khalti_token = models.CharField(max_length=100, blank=True, null=True)
    esewa_token = models.CharField(max_length=100, blank=True, null=True)
    stripe_payment_intent = models.CharField(max_length=100, blank=True, null=True)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    paid_at = models.DateTimeField(blank=True, null=True)
    
    # Additional fields
    notes = models.TextField(blank=True, null=True)
    is_priority = models.BooleanField(default=False)
    
    def save(self, *args, **kwargs):
        if not self.order_id:
            import uuid
            self.order_id = f"ORD{str(uuid.uuid4())[:8].upper()}"
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.order_id} - {self.service_name} - {self.name}"
    
    class Meta:
        ordering = ['-created_at']