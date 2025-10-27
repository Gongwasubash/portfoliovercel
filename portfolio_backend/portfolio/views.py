from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.core.mail import send_mail
from django.conf import settings
from django.utils import timezone
from .models import Project, Video, Contact, SocialMediaDesign, PrintDesign, Order
import json
from datetime import datetime

def home(request):
    social_media_designs = SocialMediaDesign.objects.all()[:3]  # Get first 3 designs
    context = {
        'social_media_designs': social_media_designs
    }
    return render(request, 'portfolio/index.html', context)

def videos(request):
    videos = Video.objects.all()
    context = {
        'videos': videos
    }
    return render(request, 'portfolio/videos.html', context)

def social_media(request):
    social_media_designs = SocialMediaDesign.objects.all()
    context = {
        'social_media_designs': social_media_designs
    }
    return render(request, 'portfolio/social-media.html', context)

def printing(request):
    print_designs = PrintDesign.objects.all()
    context = {
        'print_designs': print_designs
    }
    return render(request, 'portfolio/printing.html', context)

def services(request):
    return render(request, 'portfolio/services.html')

def view_contacts(request):
    if not request.user.is_staff:
        from django.contrib.auth.views import redirect_to_login
        return redirect_to_login(request.get_full_path())
    
    contacts = Contact.objects.all().order_by('-created_at')
    return render(request, 'portfolio/contacts.html', {'contacts': contacts})

def view_orders(request):
    if not request.user.is_staff:
        from django.contrib.auth.views import redirect_to_login
        return redirect_to_login(request.get_full_path())
    
    orders = Order.objects.all().order_by('-created_at')
    return render(request, 'portfolio/orders.html', {'orders': orders})

def view_payments(request):
    """Admin view for payment management"""
    if not request.user.is_staff:
        from django.contrib.auth.views import redirect_to_login
        return redirect_to_login(request.get_full_path())
    
    # Get payment statistics
    from django.db.models import Count, Sum, Q
    
    total_orders = Order.objects.count()
    paid_orders = Order.objects.filter(payment_status='paid').count()
    pending_orders = Order.objects.filter(payment_status='pending').count()
    failed_orders = Order.objects.filter(payment_status='failed').count()
    
    # Calculate total revenue
    total_revenue = Order.objects.filter(payment_status='paid').aggregate(
        total=Sum('price_amount')
    )['total'] or 0
    
    # Payment method breakdown
    payment_methods = Order.objects.filter(payment_status='paid').values('payment_method').annotate(
        count=Count('id')
    ).order_by('-count')
    
    # Recent payments
    recent_payments = Order.objects.filter(payment_status='paid').order_by('-paid_at')[:10]
    
    context = {
        'total_orders': total_orders,
        'paid_orders': paid_orders,
        'pending_orders': pending_orders,
        'failed_orders': failed_orders,
        'total_revenue': total_revenue,
        'payment_methods': payment_methods,
        'recent_payments': recent_payments,
    }
    
    return render(request, 'portfolio/payments.html', context)

def view_projects(request):
    if not request.user.is_staff:
        from django.contrib.auth.views import redirect_to_login
        return redirect_to_login(request.get_full_path())
    
    projects = Project.objects.all().order_by('-created_at')
    return render(request, 'portfolio/projects.html', {'projects': projects})

def view_social_media(request):
    if not request.user.is_staff:
        from django.contrib.auth.views import redirect_to_login
        return redirect_to_login(request.get_full_path())
    
    designs = SocialMediaDesign.objects.all().order_by('-created_at')
    return render(request, 'portfolio/social_media.html', {'designs': designs})

def view_print_designs(request):
    if not request.user.is_staff:
        from django.contrib.auth.views import redirect_to_login
        return redirect_to_login(request.get_full_path())
    
    designs = PrintDesign.objects.all().order_by('-created_at')
    return render(request, 'portfolio/print_designs.html', {'designs': designs})

def view_videos(request):
    if not request.user.is_staff:
        from django.contrib.auth.views import redirect_to_login
        return redirect_to_login(request.get_full_path())
    
    videos = Video.objects.all().order_by('-created_at')
    return render(request, 'portfolio/videos_admin.html', {'videos': videos})

def projects_api(request):
    projects = Project.objects.all().values()
    return JsonResponse(list(projects), safe=False)

def videos_api(request):
    videos = Video.objects.all().values()
    return JsonResponse(list(videos), safe=False)

@csrf_exempt
def contact_api(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            
            # Save to database
            contact = Contact.objects.create(
                name=data['name'],
                email=data['email'],
                phone=data.get('phone', ''),
                message=data['message']
            )
            
            # Send confirmation email to user
            user_subject = "Thank you for contacting Subash Gongwa - Portfolio"
            user_message = f"""
Hi {data['name']},

Thank you for reaching out! I have received your message and will get back to you soon.

Your message:
{data['message']}

Best regards,
Subash Gongwa
Graphic Designer
Email: subashgongwanepal@gmail.com
Phone: +977 984-0564096
            """
            
            # Send notification to owner
            owner_subject = f"New Contact Form Submission from {data['name']}"
            owner_message = f"""
New contact form submission:

Name: {data['name']}
Email: {data['email']}
Phone: {data.get('phone', 'Not provided')}
Message: {data['message']}

Submitted at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
            """
            
            # Send email to user
            send_mail(
                user_subject,
                user_message,
                'subashgongwanepal@gmail.com',
                [data['email']],
                fail_silently=True,
            )
            
            # Send notification to owner
            send_mail(
                owner_subject,
                owner_message,
                'subashgongwanepal@gmail.com',
                ['subashgongwanepal@gmail.com'],
                fail_silently=True,
            )
            
            return JsonResponse({'status': 'success', 'message': 'Email sent successfully!'})
            
        except Exception as e:
            print(f"Contact form error: {e}")
            return JsonResponse({'status': 'error', 'message': str(e)})
    
    return JsonResponse({'status': 'error', 'message': 'Invalid request method'})

@csrf_exempt
def send_email(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            
            subject = f"Portfolio Contact: {data['subject']}"
            message = f"""
New message from your portfolio:

Name: {data['name']}
Email: {data['email']}
Subject: {data['subject']}
Message:
{data['message']}
            """
            
            send_mail(
                subject,
                message,
                data['email'],
                ['subashgongwanepal@gmail.com'],
                fail_silently=False,
            )
            
            return JsonResponse({'success': True})
            
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    
    return JsonResponse({'error': 'Invalid method'}, status=405)

def social_media_api(request):
    designs = SocialMediaDesign.objects.all().values()
    return JsonResponse(list(designs), safe=False)

@csrf_exempt
def create_order(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            
            # Extract price amount from price string
            price_str = data.get('price', '0')
            price_clean = price_str.replace('Rs.', '').replace(',', '').strip()
            price_amount = float(price_clean) if price_clean else 0.0
            
            order = Order.objects.create(
                service_name=data.get('service_name', ''),
                price=data.get('price', '0'),
                price_amount=price_amount,
                name=data.get('name', ''),
                email=data.get('email', ''),
                phone=data.get('phone', ''),
                project_details=data.get('project_details', ''),
                payment_status=data.get('payment_status', 'pending'),
                payment_method=data.get('payment_method', 'none'),
                khalti_token=data.get('khalti_token', ''),
                is_priority=data.get('is_priority', False)
            )
            
            # Send confirmation email to customer
            try:
                customer_subject = f"Order Confirmation - {order.order_id}"
                customer_message = f"""
Dear {order.name},

Thank you for your order! We have received your request.

Order Details:
- Order ID: {order.order_id}
- Service: {order.service_name}
- Amount: {order.price}
- Status: {order.get_payment_status_display()}

Project Details:
{order.project_details}

We will contact you soon to discuss your project requirements.

Best regards,
Subash Gongwa
Graphic Designer
Email: subashgongwanepal@gmail.com
Phone: +977 984-0564096
                """
                
                send_mail(
                    customer_subject,
                    customer_message,
                    settings.DEFAULT_FROM_EMAIL,
                    [order.email],
                    fail_silently=True,
                )
                
                # Send notification to admin
                admin_subject = f"New Order Received - {order.order_id}"
                admin_message = f"""
New order received!

Order Details:
- Order ID: {order.order_id}
- Customer: {order.name} ({order.email})
- Phone: {order.phone}
- Service: {order.service_name}
- Amount: {order.price}
- Payment Status: {order.get_payment_status_display()}
- Payment Method: {order.get_payment_method_display()}

Project Details:
{order.project_details}

Created at: {order.created_at.strftime('%Y-%m-%d %H:%M:%S')}
                """
                
                send_mail(
                    admin_subject,
                    admin_message,
                    settings.DEFAULT_FROM_EMAIL,
                    [settings.DEFAULT_FROM_EMAIL],
                    fail_silently=True,
                )
                
            except Exception as email_error:
                print(f"Email sending failed: {email_error}")
            
            return JsonResponse({
                'status': 'success', 
                'order_id': order.order_id,
                'message': 'Order created successfully'
            })
            
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)})
    
    return JsonResponse({'status': 'error', 'message': 'Invalid request method'})

@csrf_exempt
def process_payment(request):
    """Process payment through selected gateway"""
    if request.method == 'POST':
        try:
            from .payment_utils import PaymentProcessor, send_payment_confirmation_email, send_payment_notification_to_admin
            
            data = json.loads(request.body)
            order_id = data.get('order_id')
            payment_method = data.get('payment_method')
            payment_data = data.get('payment_data', {})
            
            if not order_id or not payment_method:
                return JsonResponse({
                    'status': 'error', 
                    'message': 'Order ID and payment method are required'
                })
            
            processor = PaymentProcessor()
            result = processor.process_payment(order_id, payment_method, payment_data)
            
            if result['success']:
                # Get the order for email notifications
                order = Order.objects.get(order_id=order_id)
                
                # Send confirmation emails
                send_payment_confirmation_email(order)
                send_payment_notification_to_admin(order)
                
                return JsonResponse({
                    'status': 'success',
                    'message': result['message'],
                    'order_id': result['order_id'],
                    'transaction_id': result.get('transaction_id')
                })
            else:
                return JsonResponse({
                    'status': 'error',
                    'message': result['error']
                })
                
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)})
    
    return JsonResponse({'status': 'error', 'message': 'Invalid request method'})

@csrf_exempt
def khalti_verify(request):
    """Legacy Khalti verification endpoint - kept for backward compatibility"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            token = data.get('token')
            amount = data.get('amount')
            order_id = data.get('order_id')
            
            # Use the new payment processor
            from .payment_utils import PaymentProcessor
            
            processor = PaymentProcessor()
            result = processor.process_payment(order_id, 'khalti', {
                'token': token,
                'amount': amount
            })
            
            if result['success']:
                return JsonResponse({'status': 'success', 'data': result})
            else:
                return JsonResponse({'status': 'error', 'message': result['error']})
                
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)})
    
    return JsonResponse({'status': 'error', 'message': 'Invalid request method'})

@csrf_exempt
def esewa_verify(request):
    """eSewa payment verification"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            order_id = data.get('order_id')
            amount = data.get('amount')
            ref_id = data.get('ref_id')
            
            from .payment_utils import PaymentProcessor
            
            processor = PaymentProcessor()
            result = processor.process_payment(order_id, 'esewa', {
                'amount': amount,
                'ref_id': ref_id
            })
            
            if result['success']:
                return JsonResponse({'status': 'success', 'data': result})
            else:
                return JsonResponse({'status': 'error', 'message': result['error']})
                
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)})
    
    return JsonResponse({'status': 'error', 'message': 'Invalid request method'})

@csrf_exempt
def stripe_verify(request):
    """Stripe payment verification"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            order_id = data.get('order_id')
            payment_intent_id = data.get('payment_intent_id')
            
            from .payment_utils import PaymentProcessor
            
            processor = PaymentProcessor()
            result = processor.process_payment(order_id, 'stripe', {
                'payment_intent_id': payment_intent_id
            })
            
            if result['success']:
                return JsonResponse({'status': 'success', 'data': result})
            else:
                return JsonResponse({'status': 'error', 'message': result['error']})
                
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)})
    
    return JsonResponse({'status': 'error', 'message': 'Invalid request method'})

@csrf_exempt
def get_payment_config(request):
    """Get payment gateway configuration"""
    if request.method == 'GET':
        try:
            payment_method = request.GET.get('method')
            
            from .payment_utils import PaymentProcessor
            
            processor = PaymentProcessor()
            config = processor.get_payment_config(payment_method)
            
            return JsonResponse({'status': 'success', 'config': config})
            
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)})
    
    return JsonResponse({'status': 'error', 'message': 'Invalid request method'})

def order_status(request, order_id):
    """Get order status"""
    try:
        order = Order.objects.get(order_id=order_id)
        
        return JsonResponse({
            'status': 'success',
            'order': {
                'order_id': order.order_id,
                'service_name': order.service_name,
                'price': order.price,
                'payment_status': order.payment_status,
                'payment_method': order.payment_method,
                'transaction_id': order.transaction_id,
                'created_at': order.created_at.isoformat(),
                'paid_at': order.paid_at.isoformat() if order.paid_at else None
            }
        })
        
    except Order.DoesNotExist:
        return JsonResponse({'status': 'error', 'message': 'Order not found'})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)})

@csrf_exempt
def stripe_create_intent(request):
    """Create Stripe payment intent"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            order_id = data.get('order_id')
            amount = data.get('amount')
            
            from .payment_utils import StripeGateway
            
            gateway = StripeGateway()
            result = gateway.create_payment_intent(amount, 'usd', order_id)
            
            if result['success']:
                return JsonResponse({
                    'status': 'success',
                    'client_secret': result['client_secret'],
                    'payment_intent_id': result['payment_intent_id']
                })
            else:
                return JsonResponse({'status': 'error', 'message': result['error']})
                
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)})
    
    return JsonResponse({'status': 'error', 'message': 'Invalid request method'})

@csrf_exempt
def esewa_success(request):
    """eSewa success callback"""
    try:
        order_id = request.GET.get('oid')
        amount = request.GET.get('amt')
        ref_id = request.GET.get('refId')
        
        if order_id and amount and ref_id:
            from .payment_utils import PaymentProcessor
            
            processor = PaymentProcessor()
            result = processor.process_payment(order_id, 'esewa', {
                'amount': amount,
                'ref_id': ref_id
            })
            
            if result['success']:
                return render(request, 'portfolio/payment_success.html', {
                    'order_id': order_id,
                    'transaction_id': ref_id,
                    'message': 'Payment successful! Your order has been confirmed.'
                })
            else:
                return render(request, 'portfolio/payment_error.html', {
                    'error': result['error']
                })
        else:
            return render(request, 'portfolio/payment_error.html', {
                'error': 'Invalid payment parameters'
            })
            
    except Exception as e:
        return render(request, 'portfolio/payment_error.html', {
            'error': str(e)
        })

def esewa_failure(request):
    """eSewa failure callback"""
    return render(request, 'portfolio/payment_error.html', {
        'error': 'Payment was cancelled or failed. Please try again.'
    })