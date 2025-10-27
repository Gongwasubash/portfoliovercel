from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('videos.html', views.videos, name='videos'),
    path('social-media.html', views.social_media, name='social_media'),
    path('printing.html', views.printing, name='printing'),
    path('services.html', views.services, name='services'),
    path('api/projects/', views.projects_api, name='projects_api'),
    path('api/videos/', views.videos_api, name='videos_api'),
    path('api/contact/', views.contact_api, name='contact_api'),
    path('api/social-media/', views.social_media_api, name='social_media_api'),
    path('send-email/', views.send_email, name='send_email'),
    path('create-order/', views.create_order, name='create_order'),
    path('contacts/', views.view_contacts, name='view_contacts'),
    path('khalti-verify/', views.khalti_verify, name='khalti_verify'),
    path('process-payment/', views.process_payment, name='process_payment'),
    path('esewa-verify/', views.esewa_verify, name='esewa_verify'),
    path('stripe-verify/', views.stripe_verify, name='stripe_verify'),
    path('payment-config/', views.get_payment_config, name='payment_config'),
    path('order-status/<str:order_id>/', views.order_status, name='order_status'),
    path('stripe-create-intent/', views.stripe_create_intent, name='stripe_create_intent'),
    path('esewa-success/', views.esewa_success, name='esewa_success'),
    path('esewa-failure/', views.esewa_failure, name='esewa_failure'),
]