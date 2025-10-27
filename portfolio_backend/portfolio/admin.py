from django.contrib import admin
from .models import Project, Video, Contact, SocialMediaDesign, PrintDesign, Order

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'created_at']
    list_filter = ['category', 'created_at']
    search_fields = ['title', 'description']

@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):
    list_display = ['title', 'created_at']
    search_fields = ['title']

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'phone', 'created_at']
    list_filter = ['created_at']
    search_fields = ['name', 'email']
    readonly_fields = ['created_at']
    
    def has_module_permission(self, request):
        return request.user.is_staff
    
    def has_view_permission(self, request, obj=None):
        return request.user.is_staff
    
    def has_change_permission(self, request, obj=None):
        return request.user.is_superuser
    
    def has_delete_permission(self, request, obj=None):
        return request.user.is_superuser

@admin.register(SocialMediaDesign)
class SocialMediaDesignAdmin(admin.ModelAdmin):
    list_display = ['title', 'platform', 'created_at']
    list_filter = ['platform', 'created_at']
    search_fields = ['title', 'description']

@admin.register(PrintDesign)
class PrintDesignAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'created_at']
    list_filter = ['category', 'created_at']
    search_fields = ['title', 'description']

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['order_id', 'service_name', 'name', 'email', 'price', 'payment_status', 'payment_method', 'created_at']
    list_filter = ['payment_status', 'payment_method', 'is_priority', 'created_at']
    search_fields = ['order_id', 'name', 'email', 'service_name']
    readonly_fields = ['order_id', 'created_at', 'updated_at', 'paid_at']
    fieldsets = (
        ('Order Information', {
            'fields': ('order_id', 'service_name', 'price', 'price_amount', 'is_priority')
        }),
        ('Customer Information', {
            'fields': ('name', 'email', 'phone', 'project_details')
        }),
        ('Payment Information', {
            'fields': ('payment_status', 'payment_method', 'transaction_id', 'khalti_token', 'esewa_token', 'stripe_payment_intent')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at', 'paid_at')
        }),
        ('Additional', {
            'fields': ('notes', 'payment_gateway_response')
        })
    )
    
    def has_module_permission(self, request):
        return request.user.is_staff
    
    def has_view_permission(self, request, obj=None):
        return request.user.is_staff
    
    def has_change_permission(self, request, obj=None):
        return request.user.is_superuser
    
    def has_delete_permission(self, request, obj=None):
        return request.user.is_superuser
