# Payment Gateway Configuration
# This file contains all payment gateway settings and configurations

import os
from decouple import config

# Payment Gateway Settings
PAYMENT_SETTINGS = {
    'TEST_MODE': config('PAYMENT_TEST_MODE', default=True, cast=bool),
    'DEFAULT_CURRENCY': 'NPR',  # Nepalese Rupee
    'TIMEOUT': 30,  # seconds
}

# Khalti Configuration
KHALTI_CONFIG = {
    'TEST': {
        'PUBLIC_KEY': 'test_public_key_dc74e0fd57cb46cd93832aee0a390234',
        'SECRET_KEY': 'test_secret_key_f59e8b7d18b4499ca40f68195a846e9b',
        'VERIFY_URL': 'https://khalti.com/api/v2/payment/verify/',
    },
    'LIVE': {
        'PUBLIC_KEY': config('KHALTI_PUBLIC_KEY', default=''),
        'SECRET_KEY': config('KHALTI_SECRET_KEY', default=''),
        'VERIFY_URL': 'https://khalti.com/api/v2/payment/verify/',
    }
}

# eSewa Configuration
ESEWA_CONFIG = {
    'TEST': {
        'MERCHANT_CODE': 'EPAYTEST',
        'SECRET_KEY': '8gBm/:&EnhH.1/q',
        'PAYMENT_URL': 'https://uat.esewa.com.np/epay/main',
        'VERIFY_URL': 'https://uat.esewa.com.np/epay/transrec',
    },
    'LIVE': {
        'MERCHANT_CODE': config('ESEWA_MERCHANT_CODE', default=''),
        'SECRET_KEY': config('ESEWA_SECRET_KEY', default=''),
        'PAYMENT_URL': 'https://esewa.com.np/epay/main',
        'VERIFY_URL': 'https://esewa.com.np/epay/transrec',
    }
}

# Stripe Configuration
STRIPE_CONFIG = {
    'TEST': {
        'PUBLISHABLE_KEY': config('STRIPE_TEST_PUBLISHABLE_KEY', default='pk_test_51234567890abcdef'),
        'SECRET_KEY': config('STRIPE_TEST_SECRET_KEY', default='sk_test_51234567890abcdef'),
        'WEBHOOK_SECRET': config('STRIPE_TEST_WEBHOOK_SECRET', default=''),
    },
    'LIVE': {
        'PUBLISHABLE_KEY': config('STRIPE_LIVE_PUBLISHABLE_KEY', default=''),
        'SECRET_KEY': config('STRIPE_LIVE_SECRET_KEY', default=''),
        'WEBHOOK_SECRET': config('STRIPE_LIVE_WEBHOOK_SECRET', default=''),
    }
}

# Bank Transfer Configuration
BANK_TRANSFER_CONFIG = {
    'BANK_NAME': 'Nepal Investment Bank',
    'ACCOUNT_NAME': 'Subash Gongwa',
    'ACCOUNT_NUMBER': config('BANK_ACCOUNT_NUMBER', default='1234567890'),
    'BRANCH': 'Kathmandu',
    'SWIFT_CODE': config('BANK_SWIFT_CODE', default='NIBLNPKT'),
}

# Payment Method Configuration
PAYMENT_METHODS = {
    'khalti': {
        'name': 'Khalti',
        'description': 'Digital wallet, Banking, Mobile Banking',
        'icon': 'khalti-icon.png',
        'enabled': True,
        'fee_percentage': 0,  # No additional fee
        'min_amount': 10,
        'max_amount': 100000,
        'currencies': ['NPR'],
    },
    'esewa': {
        'name': 'eSewa',
        'description': 'Digital wallet payment',
        'icon': 'esewa-icon.png',
        'enabled': True,
        'fee_percentage': 0,
        'min_amount': 10,
        'max_amount': 100000,
        'currencies': ['NPR'],
    },
    'stripe': {
        'name': 'Credit/Debit Card',
        'description': 'Visa, Mastercard, American Express',
        'icon': 'stripe-icon.png',
        'enabled': True,
        'fee_percentage': 2.9,  # Stripe fee
        'min_amount': 1,
        'max_amount': 999999,
        'currencies': ['USD', 'EUR', 'GBP'],
    },
    'bank_transfer': {
        'name': 'Bank Transfer',
        'description': 'Direct bank transfer',
        'icon': 'bank-icon.png',
        'enabled': True,
        'fee_percentage': 0,
        'min_amount': 100,
        'max_amount': 999999,
        'currencies': ['NPR'],
    },
}

# Email Configuration for Payment Notifications
EMAIL_CONFIG = {
    'SEND_CUSTOMER_CONFIRMATION': True,
    'SEND_ADMIN_NOTIFICATION': True,
    'CUSTOMER_EMAIL_TEMPLATE': 'portfolio/emails/payment_confirmation.html',
    'ADMIN_EMAIL_TEMPLATE': 'portfolio/emails/payment_notification.html',
}

# Security Configuration
SECURITY_CONFIG = {
    'MAX_PAYMENT_ATTEMPTS': 3,
    'PAYMENT_TIMEOUT': 900,  # 15 minutes
    'REQUIRE_EMAIL_VERIFICATION': False,
    'ENABLE_FRAUD_DETECTION': True,
    'LOG_ALL_TRANSACTIONS': True,
}

# Webhook Configuration
WEBHOOK_CONFIG = {
    'KHALTI_WEBHOOK_URL': '/webhooks/khalti/',
    'ESEWA_WEBHOOK_URL': '/webhooks/esewa/',
    'STRIPE_WEBHOOK_URL': '/webhooks/stripe/',
    'VERIFY_WEBHOOK_SIGNATURES': True,
}

# Currency Exchange Rates (for display purposes)
EXCHANGE_RATES = {
    'USD_TO_NPR': 133.50,
    'EUR_TO_NPR': 145.20,
    'GBP_TO_NPR': 165.80,
}

# Service Pricing Configuration
SERVICE_PRICING = {
    'Logo Design': {'base_price': 1500, 'priority_multiplier': 1.5},
    'Business Card Design': {'base_price': 500, 'priority_multiplier': 1.5},
    'ID Card Design': {'base_price': 300, 'priority_multiplier': 1.5},
    'Lanyard Design': {'base_price': 400, 'priority_multiplier': 1.5},
    'Banner Design': {'base_price': 700, 'priority_multiplier': 1.5},
    'Sticker or Label Design': {'base_price': 300, 'priority_multiplier': 1.5},
    'Menu Card Design': {'base_price': 800, 'priority_multiplier': 1.5},
    'Poster Design': {'base_price': 600, 'priority_multiplier': 1.5},
    'Social Media Post': {'base_price': 300, 'priority_multiplier': 1.5},
    'Certificate / Medal Design': {'base_price': 500, 'priority_multiplier': 1.5},
    'Invitation Card': {'base_price': 400, 'priority_multiplier': 1.5},
}

def get_payment_config(gateway, test_mode=None):
    """Get payment gateway configuration"""
    if test_mode is None:
        test_mode = PAYMENT_SETTINGS['TEST_MODE']
    
    mode = 'TEST' if test_mode else 'LIVE'
    
    configs = {
        'khalti': KHALTI_CONFIG,
        'esewa': ESEWA_CONFIG,
        'stripe': STRIPE_CONFIG,
    }
    
    if gateway in configs:
        return configs[gateway][mode]
    
    return {}

def get_service_price(service_name, is_priority=False):
    """Calculate service price with priority option"""
    if service_name not in SERVICE_PRICING:
        return 0
    
    config = SERVICE_PRICING[service_name]
    base_price = config['base_price']
    
    if is_priority:
        return int(base_price * config['priority_multiplier'])
    
    return base_price

def is_payment_method_enabled(method):
    """Check if payment method is enabled"""
    return PAYMENT_METHODS.get(method, {}).get('enabled', False)

def get_payment_fee(method, amount):
    """Calculate payment processing fee"""
    if method not in PAYMENT_METHODS:
        return 0
    
    fee_percentage = PAYMENT_METHODS[method]['fee_percentage']
    return (amount * fee_percentage) / 100

def convert_currency(amount, from_currency, to_currency):
    """Convert currency using exchange rates"""
    if from_currency == to_currency:
        return amount
    
    # Convert to NPR first, then to target currency
    if from_currency != 'NPR':
        rate_key = f"{from_currency}_TO_NPR"
        if rate_key in EXCHANGE_RATES:
            amount = amount * EXCHANGE_RATES[rate_key]
        else:
            return amount  # No conversion available
    
    if to_currency != 'NPR':
        rate_key = f"{to_currency}_TO_NPR"
        if rate_key in EXCHANGE_RATES:
            amount = amount / EXCHANGE_RATES[rate_key]
    
    return round(amount, 2)