import requests
import json
import hashlib
import hmac
import base64
from decimal import Decimal
from django.conf import settings
from django.utils import timezone
from .models import Order

class PaymentGateway:
    """Base payment gateway class"""
    
    def __init__(self):
        self.test_mode = getattr(settings, 'PAYMENT_TEST_MODE', True)
    
    def process_payment(self, order, payment_data):
        raise NotImplementedError("Subclasses must implement process_payment")
    
    def verify_payment(self, payment_data):
        raise NotImplementedError("Subclasses must implement verify_payment")

class KhaltiGateway(PaymentGateway):
    """Khalti payment gateway integration"""
    
    def __init__(self):
        super().__init__()
        self.public_key = "test_public_key_dc74e0fd57cb46cd93832aee0a390234"
        self.secret_key = "test_secret_key_f59e8b7d18b4499ca40f68195a846e9b"
        self.verify_url = "https://khalti.com/api/v2/payment/verify/"
    
    def verify_payment(self, token, amount):
        """Verify Khalti payment"""
        try:
            headers = {
                "Authorization": f"Key {self.secret_key}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "token": token,
                "amount": amount
            }
            
            response = requests.post(self.verify_url, headers=headers, json=payload)
            
            if response.status_code == 200:
                return {
                    'success': True,
                    'data': response.json()
                }
            else:
                return {
                    'success': False,
                    'error': f"Verification failed: {response.text}"
                }
                
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }

class ESewaGateway(PaymentGateway):
    """eSewa payment gateway integration"""
    
    def __init__(self):
        super().__init__()
        self.merchant_code = "EPAYTEST"  # Test merchant code
        self.secret_key = "8gBm/:&EnhH.1/q"  # Test secret key
        self.payment_url = "https://uat.esewa.com.np/epay/main"
        self.verify_url = "https://uat.esewa.com.np/epay/transrec"
    
    def generate_signature(self, message):
        """Generate eSewa signature"""
        return base64.b64encode(
            hmac.new(
                self.secret_key.encode(),
                message.encode(),
                hashlib.sha256
            ).digest()
        ).decode()
    
    def verify_payment(self, order_id, amount, ref_id):
        """Verify eSewa payment"""
        try:
            params = {
                'amt': amount,
                'rid': ref_id,
                'pid': order_id,
                'scd': self.merchant_code
            }
            
            response = requests.get(self.verify_url, params=params)
            
            if response.status_code == 200 and "Success" in response.text:
                return {
                    'success': True,
                    'data': {'transaction_id': ref_id, 'response': response.text}
                }
            else:
                return {
                    'success': False,
                    'error': f"Verification failed: {response.text}"
                }
                
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }

class StripeGateway(PaymentGateway):
    """Stripe payment gateway integration"""
    
    def __init__(self):
        super().__init__()
        # Test keys - replace with actual keys in production
        self.publishable_key = "pk_test_51234567890abcdef"
        self.secret_key = "sk_test_51234567890abcdef"
    
    def create_payment_intent(self, amount, currency='usd', order_id=None):
        """Create Stripe payment intent"""
        try:
            import stripe
            stripe.api_key = self.secret_key
            
            intent = stripe.PaymentIntent.create(
                amount=int(amount * 100),  # Convert to cents
                currency=currency,
                metadata={'order_id': order_id} if order_id else {}
            )
            
            return {
                'success': True,
                'client_secret': intent.client_secret,
                'payment_intent_id': intent.id
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    def verify_payment(self, payment_intent_id):
        """Verify Stripe payment"""
        try:
            import stripe
            stripe.api_key = self.secret_key
            
            intent = stripe.PaymentIntent.retrieve(payment_intent_id)
            
            if intent.status == 'succeeded':
                return {
                    'success': True,
                    'data': {
                        'transaction_id': intent.id,
                        'amount': intent.amount / 100,
                        'currency': intent.currency
                    }
                }
            else:
                return {
                    'success': False,
                    'error': f"Payment not completed. Status: {intent.status}"
                }
                
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }

class PaymentProcessor:
    """Main payment processor class"""
    
    def __init__(self):
        self.gateways = {
            'khalti': KhaltiGateway(),
            'esewa': ESewaGateway(),
            'stripe': StripeGateway()
        }
    
    def process_payment(self, order_id, payment_method, payment_data):
        """Process payment through selected gateway"""
        try:
            order = Order.objects.get(order_id=order_id)
            
            if payment_method not in self.gateways:
                return {
                    'success': False,
                    'error': f"Unsupported payment method: {payment_method}"
                }
            
            gateway = self.gateways[payment_method]
            
            # Update order status to processing
            order.payment_status = 'processing'
            order.payment_method = payment_method
            order.save()
            
            # Process payment based on method
            if payment_method == 'khalti':
                result = gateway.verify_payment(
                    payment_data.get('token'),
                    payment_data.get('amount')
                )
            elif payment_method == 'esewa':
                result = gateway.verify_payment(
                    order.order_id,
                    payment_data.get('amount'),
                    payment_data.get('ref_id')
                )
            elif payment_method == 'stripe':
                result = gateway.verify_payment(
                    payment_data.get('payment_intent_id')
                )
            
            if result['success']:
                # Payment successful
                order.payment_status = 'paid'
                order.paid_at = timezone.now()
                order.transaction_id = result['data'].get('transaction_id')
                order.payment_gateway_response = result['data']
                order.save()
                
                return {
                    'success': True,
                    'message': 'Payment processed successfully',
                    'order_id': order.order_id,
                    'transaction_id': order.transaction_id
                }
            else:
                # Payment failed
                order.payment_status = 'failed'
                order.notes = result.get('error', 'Payment verification failed')
                order.save()
                
                return {
                    'success': False,
                    'error': result.get('error', 'Payment verification failed')
                }
                
        except Order.DoesNotExist:
            return {
                'success': False,
                'error': 'Order not found'
            }
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    def get_payment_config(self, payment_method):
        """Get payment gateway configuration for frontend"""
        if payment_method == 'khalti':
            return {
                'public_key': self.gateways['khalti'].public_key,
                'payment_url': 'https://khalti.com/api/v2/payment/verify/'
            }
        elif payment_method == 'esewa':
            return {
                'merchant_code': self.gateways['esewa'].merchant_code,
                'payment_url': self.gateways['esewa'].payment_url
            }
        elif payment_method == 'stripe':
            return {
                'publishable_key': self.gateways['stripe'].publishable_key
            }
        
        return {}

# Utility functions
def send_payment_confirmation_email(order):
    """Send payment confirmation email to customer"""
    from django.core.mail import send_mail
    from django.template.loader import render_to_string
    
    try:
        subject = f"Payment Confirmation - Order #{order.order_id}"
        
        message = f"""
Dear {order.name},

Thank you for your payment! Your order has been confirmed.

Order Details:
- Order ID: {order.order_id}
- Service: {order.service_name}
- Amount: {order.price}
- Payment Method: {order.get_payment_method_display()}
- Transaction ID: {order.transaction_id}

We will start working on your project and contact you soon with updates.

Best regards,
Subash Gongwa
Portfolio Team
        """
        
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL,
            [order.email],
            fail_silently=False,
        )
        
        return True
        
    except Exception as e:
        print(f"Failed to send confirmation email: {e}")
        return False

def send_payment_notification_to_admin(order):
    """Send payment notification to admin"""
    from django.core.mail import send_mail
    
    try:
        subject = f"New Payment Received - Order #{order.order_id}"
        
        message = f"""
New payment received!

Order Details:
- Order ID: {order.order_id}
- Customer: {order.name} ({order.email})
- Service: {order.service_name}
- Amount: {order.price}
- Payment Method: {order.get_payment_method_display()}
- Transaction ID: {order.transaction_id}
- Phone: {order.phone}

Project Details:
{order.project_details}

Please check the admin panel for more details.
        """
        
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL,
            [settings.DEFAULT_FROM_EMAIL],
            fail_silently=False,
        )
        
        return True
        
    except Exception as e:
        print(f"Failed to send admin notification: {e}")
        return False