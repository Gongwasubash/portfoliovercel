// Enhanced Payment System
class PaymentSystem {
    constructor() {
        this.currentOrder = null;
        this.paymentGateways = {
            khalti: null,
            stripe: null
        };
        this.init();
    }

    init() {
        this.setupKhalti();
        this.setupEventListeners();
    }

    setupKhalti() {
        // Khalti configuration
        const khaltiConfig = {
            "publicKey": "test_public_key_dc74e0fd57cb46cd93832aee0a390234",
            "productIdentity": "portfolio_service",
            "productName": "Design Service",
            "productUrl": window.location.href,
            "paymentPreference": [
                "KHALTI",
                "EBANKING",
                "MOBILE_BANKING",
                "CONNECT_IPS",
                "SCT",
            ],
            "eventHandler": {
                onSuccess: (payload) => this.handleKhaltiSuccess(payload),
                onError: (error) => this.handlePaymentError('Khalti', error),
                onClose: () => console.log('Khalti widget closed')
            }
        };

        if (typeof KhaltiCheckout !== 'undefined') {
            this.paymentGateways.khalti = new KhaltiCheckout(khaltiConfig);
        }
    }

    setupEventListeners() {
        // Payment method selection
        document.addEventListener('change', (e) => {
            if (e.target.name === 'payment_method') {
                this.handlePaymentMethodChange(e.target.value);
            }
        });

        // Payment buttons
        document.addEventListener('click', (e) => {
            if (e.target.classList.contains('pay-btn')) {
                e.preventDefault();
                const method = e.target.dataset.method;
                this.processPayment(method);
            }
        });
    }

    handlePaymentMethodChange(method) {
        // Update pay button
        const payButton = document.querySelector('.pay-btn');
        if (payButton) {
            payButton.dataset.method = method;
            payButton.textContent = this.getPayButtonText(method);
        }
    }

    getPayButtonText(method) {
        const texts = {
            'khalti': 'Pay with Khalti',
            'esewa': 'Pay with eSewa',
            'stripe': 'Pay with Card',
            'bank_transfer': 'Bank Transfer',
            'none': 'Order Without Payment'
        };
        return texts[method] || 'Pay Now';
    }

    async createOrder(formData) {
        try {
            const response = await fetch('/create-order/', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(formData)
            });

            const result = await response.json();
            
            if (result.status === 'success') {
                this.currentOrder = {
                    id: result.order_id,
                    amount: this.extractAmount(formData.price)
                };
                return result;
            } else {
                throw new Error(result.message);
            }
        } catch (error) {
            console.error('Order creation failed:', error);
            throw error;
        }
    }

    extractAmount(priceString) {
        return parseInt(priceString.replace(/[^0-9]/g, ''));
    }

    async processPayment(method) {
        if (!this.validateForm()) return;

        try {
            // Show loading
            this.showLoading(true);

            // Create order first
            const formData = this.getFormData();
            formData.payment_method = method;

            const orderResult = await this.createOrder(formData);
            
            if (method === 'none') {
                this.showSuccess('Order submitted successfully! We will contact you soon.');
                this.closeModal();
                return;
            }

            // Process payment based on method
            switch (method) {
                case 'khalti':
                    await this.processKhaltiPayment();
                    break;
                case 'esewa':
                    this.showSuccess('eSewa payment will be implemented soon.');
                    this.closeModal();
                    break;
                default:
                    throw new Error('Unsupported payment method');
            }

        } catch (error) {
            this.showError(error.message);
        } finally {
            this.showLoading(false);
        }
    }

    async processKhaltiPayment() {
        if (!this.paymentGateways.khalti) {
            throw new Error('Khalti is not initialized');
        }

        const amount = this.currentOrder.amount * 100; // Convert to paisa
        this.paymentGateways.khalti.show({ amount });
    }

    async handleKhaltiSuccess(payload) {
        try {
            const result = await this.verifyPayment('khalti', {
                token: payload.token,
                amount: payload.amount
            });

            if (result.status === 'success') {
                this.showSuccess('Payment successful! Order confirmed. We will contact you soon.');
                this.closeModal();
            } else {
                this.showError('Payment verification failed. Please contact support.');
            }
        } catch (error) {
            this.showError('Payment verification failed. Please contact support.');
        }
    }

    async verifyPayment(method, paymentData) {
        const endpoints = {
            'khalti': '/khalti-verify/',
            'esewa': '/esewa-verify/',
            'stripe': '/stripe-verify/'
        };

        const response = await fetch(endpoints[method], {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                order_id: this.currentOrder.id,
                ...paymentData
            })
        });

        return await response.json();
    }

    handlePaymentError(gateway, error) {
        console.error(`${gateway} payment error:`, error);
        this.showError(`Payment failed. Please try again or contact support.`);
    }

    validateForm() {
        const requiredFields = ['orderName', 'orderEmail', 'orderPhone', 'orderDetails'];
        
        for (const fieldId of requiredFields) {
            const field = document.getElementById(fieldId);
            if (!field || !field.value.trim()) {
                this.showError('Please fill all required fields');
                return false;
            }
        }

        // Email validation
        const email = document.getElementById('orderEmail').value;
        const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        if (!emailRegex.test(email)) {
            this.showError('Please enter a valid email address');
            return false;
        }

        return true;
    }

    getFormData() {
        return {
            service_name: window.currentService || currentService,
            price: window.currentPrice || currentPrice,
            name: document.getElementById('orderName').value,
            email: document.getElementById('orderEmail').value,
            phone: document.getElementById('orderPhone').value,
            project_details: document.getElementById('orderDetails').value,
            is_priority: document.getElementById('priorityOrder')?.checked || false
        };
    }

    showLoading(show) {
        const loader = document.querySelector('.payment-loader');
        if (loader) {
            loader.style.display = show ? 'block' : 'none';
        }
    }

    showSuccess(message) {
        this.showNotification(message, 'success');
    }

    showError(message) {
        this.showNotification(message, 'error');
    }

    showNotification(message, type) {
        // Create notification element
        const notification = document.createElement('div');
        notification.className = `notification ${type}`;
        notification.innerHTML = `
            <div class="notification-content">
                <span class="notification-icon">${type === 'success' ? '✅' : '❌'}</span>
                <span class="notification-message">${message}</span>
                <button class="notification-close" onclick="this.parentElement.parentElement.remove()">×</button>
            </div>
        `;

        // Add to page
        document.body.appendChild(notification);

        // Auto remove after 5 seconds
        setTimeout(() => {
            if (notification.parentElement) {
                notification.remove();
            }
        }, 5000);
    }

    closeModal() {
        const modal = document.getElementById('orderModal');
        if (modal) {
            modal.style.display = 'none';
            document.getElementById('orderForm').reset();
        }
        this.currentOrder = null;
    }
}

// Initialize payment system when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
    window.paymentSystem = new PaymentSystem();
});

// Enhanced order modal functions
function openOrderModal(serviceName, price) {
    window.currentService = serviceName;
    window.currentPrice = price;
    
    document.getElementById('serviceTitle').textContent = serviceName;
    document.getElementById('servicePrice').textContent = price;
    document.getElementById('orderModal').style.display = 'block';
    
    // Reset payment method selection
    const defaultMethod = document.querySelector('input[name="payment_method"][value="khalti"]');
    if (defaultMethod) {
        defaultMethod.checked = true;
        if (window.paymentSystem) {
            window.paymentSystem.handlePaymentMethodChange('khalti');
        }
    }
}

function closeOrderModal() {
    if (window.paymentSystem) {
        window.paymentSystem.closeModal();
    }
}

// Global variables for backward compatibility
let currentService = '';
let currentPrice = '';