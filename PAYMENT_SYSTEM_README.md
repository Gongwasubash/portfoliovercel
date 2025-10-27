# 💳 Full-Fledged Payment System Documentation

## Overview
This is a comprehensive payment system integrated into your Django portfolio website, supporting multiple payment gateways and providing a seamless checkout experience for your design services.

## 🚀 Features

### Payment Gateways Supported
- **Khalti** - Nepal's popular digital wallet
- **eSewa** - Digital wallet payment
- **Stripe** - International credit/debit cards
- **Bank Transfer** - Direct bank transfer option
- **Order Without Payment** - For later payment

### Key Features
- ✅ Multiple payment methods in one interface
- ✅ Real-time payment verification
- ✅ Automatic order tracking with unique Order IDs
- ✅ Email notifications for customers and admin
- ✅ Payment status tracking (Pending, Processing, Paid, Failed, etc.)
- ✅ Priority order option (+50% fee for faster delivery)
- ✅ Comprehensive admin dashboard for payment analytics
- ✅ Mobile-responsive payment interface
- ✅ Security features and fraud protection
- ✅ Payment success/error pages
- ✅ QR code support for mobile payments

## 📁 File Structure

```
portfolio_backend/
├── portfolio/
│   ├── models.py                 # Enhanced Order model
│   ├── views.py                  # Payment processing views
│   ├── urls.py                   # Payment endpoints
│   ├── payment_utils.py          # Payment gateway integrations
│   └── templates/portfolio/
│       ├── enhanced_order_modal.html
│       ├── payments.html         # Admin dashboard
│       ├── payment_success.html
│       └── payment_error.html
├── static/
│   └── enhanced-payment.js       # Frontend payment system
├── payment_config.py             # Payment configuration
└── requirements.txt              # Updated dependencies
```

## 🛠️ Installation & Setup

### 1. Install Dependencies
```bash
cd portfolio_backend
pip install -r requirements.txt
```

### 2. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Environment Variables
Create a `.env` file in your project root:

```env
# Payment Gateway Keys (Test Mode)
PAYMENT_TEST_MODE=True

# Khalti (Get from https://khalti.com/)
KHALTI_PUBLIC_KEY=your_khalti_public_key
KHALTI_SECRET_KEY=your_khalti_secret_key

# eSewa (Get from https://esewa.com.np/)
ESEWA_MERCHANT_CODE=your_esewa_merchant_code
ESEWA_SECRET_KEY=your_esewa_secret_key

# Stripe (Get from https://stripe.com/)
STRIPE_TEST_PUBLISHABLE_KEY=pk_test_...
STRIPE_TEST_SECRET_KEY=sk_test_...
STRIPE_LIVE_PUBLISHABLE_KEY=pk_live_...
STRIPE_LIVE_SECRET_KEY=sk_live_...

# Bank Details
BANK_ACCOUNT_NUMBER=your_bank_account_number
BANK_SWIFT_CODE=your_bank_swift_code

# Email Settings
EMAIL_HOST_USER=your_email@gmail.com
EMAIL_HOST_PASSWORD=your_app_password
```

### 4. Update Settings
Add to your `settings.py`:

```python
# Import payment configuration
from payment_config import *

# Add to INSTALLED_APPS if not already present
INSTALLED_APPS = [
    # ... other apps
    'portfolio',
]
```

## 🎯 How It Works

### 1. Customer Journey
1. Customer visits `/services.html`
2. Clicks "Order Now" on any service
3. Enhanced modal opens with:
   - Customer information form
   - Payment method selection
   - Priority order option
4. Selects payment method and clicks pay
5. Redirected to payment gateway or shows bank details
6. Payment processed and verified
7. Confirmation emails sent
8. Redirected to success page

### 2. Payment Flow
```
Order Creation → Payment Processing → Verification → Confirmation → Email Notifications
```

### 3. Order Statuses
- **Pending** - Order created, payment not initiated
- **Processing** - Payment in progress
- **Paid** - Payment successful and verified
- **Failed** - Payment failed or rejected
- **Refunded** - Payment refunded
- **Cancelled** - Order cancelled

## 🔧 Configuration

### Payment Methods
Edit `payment_config.py` to enable/disable payment methods:

```python
PAYMENT_METHODS = {
    'khalti': {
        'enabled': True,
        'min_amount': 10,
        'max_amount': 100000,
    },
    # ... other methods
}
```

### Service Pricing
Update service prices in `payment_config.py`:

```python
SERVICE_PRICING = {
    'Logo Design': {'base_price': 1500, 'priority_multiplier': 1.5},
    'Business Card Design': {'base_price': 500, 'priority_multiplier': 1.5},
    # ... other services
}
```

## 📊 Admin Dashboard

Access the payment dashboard at `/admin/payments/` to view:
- Total orders and revenue statistics
- Payment method breakdown
- Recent payments table
- Success rate analytics
- Payment status distribution

## 🔐 Security Features

- CSRF protection on all payment endpoints
- Payment verification through gateway APIs
- Transaction logging
- Fraud detection capabilities
- Secure webhook handling
- Input validation and sanitization

## 📱 API Endpoints

### Payment Processing
- `POST /create-order/` - Create new order
- `POST /process-payment/` - Process payment through selected gateway
- `POST /khalti-verify/` - Verify Khalti payment
- `POST /esewa-verify/` - Verify eSewa payment
- `POST /stripe-verify/` - Verify Stripe payment
- `GET /order-status/<order_id>/` - Get order status

### Gateway Specific
- `POST /stripe-create-intent/` - Create Stripe payment intent
- `GET /esewa-success/` - eSewa success callback
- `GET /esewa-failure/` - eSewa failure callback
- `GET /payment-config/` - Get payment gateway configuration

## 🎨 Customization

### Frontend Styling
The payment modal uses CSS custom properties for theming:
```css
:root {
    --card-bg: #ffffff;
    --text-color: #333333;
    --border-color: #e9ecef;
    --input-bg: #ffffff;
}
```

### Email Templates
Customize email templates in:
- Customer confirmation: Auto-generated in views
- Admin notification: Auto-generated in views

## 🧪 Testing

### Test Payment Credentials

**Khalti Test:**
- Use test public key: `test_public_key_dc74e0fd57cb46cd93832aee0a390234`
- Test phone: `9800000000`
- Test OTP: `123456`

**eSewa Test:**
- Use merchant code: `EPAYTEST`
- Test success URL will be called automatically

**Stripe Test:**
- Use test card: `4242424242424242`
- Any future expiry date
- Any 3-digit CVC

### Testing Checklist
- [ ] Order creation works
- [ ] All payment methods functional
- [ ] Email notifications sent
- [ ] Payment verification works
- [ ] Success/error pages display correctly
- [ ] Admin dashboard shows data
- [ ] Mobile responsiveness

## 🚀 Deployment

### Production Setup
1. Set `PAYMENT_TEST_MODE=False` in production
2. Update all API keys to live credentials
3. Configure proper email settings
4. Set up SSL certificate
5. Configure webhook endpoints
6. Test all payment flows

### Environment Variables for Production
```env
PAYMENT_TEST_MODE=False
KHALTI_PUBLIC_KEY=live_public_key_...
KHALTI_SECRET_KEY=live_secret_key_...
STRIPE_LIVE_PUBLISHABLE_KEY=pk_live_...
STRIPE_LIVE_SECRET_KEY=sk_live_...
```

## 📞 Support & Troubleshooting

### Common Issues

**Payment not processing:**
- Check API keys are correct
- Verify internet connectivity
- Check gateway status pages

**Emails not sending:**
- Verify SMTP settings
- Check email credentials
- Ensure less secure apps enabled (Gmail)

**Orders not appearing:**
- Check database migrations
- Verify model fields
- Check admin permissions

### Debug Mode
Enable debug logging in `settings.py`:
```python
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'file': {
            'level': 'DEBUG',
            'class': 'logging.FileHandler',
            'filename': 'payment_debug.log',
        },
    },
    'loggers': {
        'portfolio.payment_utils': {
            'handlers': ['file'],
            'level': 'DEBUG',
            'propagate': True,
        },
    },
}
```

## 🔄 Updates & Maintenance

### Regular Tasks
- Monitor payment success rates
- Update exchange rates
- Review failed payments
- Update gateway API versions
- Backup transaction data

### Version History
- **v1.0** - Initial payment system with Khalti
- **v2.0** - Added multiple payment gateways
- **v2.1** - Enhanced admin dashboard
- **v2.2** - Added priority orders and better UX

## 📄 License
This payment system is part of your portfolio project. Ensure compliance with payment gateway terms of service.

## 🤝 Contributing
For improvements or bug fixes:
1. Test thoroughly in development
2. Update documentation
3. Ensure backward compatibility
4. Follow security best practices

---

**Need Help?** Contact: subashgongwanepal@gmail.com

**Last Updated:** January 2025