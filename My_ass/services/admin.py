from django.contrib import admin
from .models import (
    Booking,
    Category,
    ContactMessage,
    Review,
    Service,
    ServiceProvider,
)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'provider_count_label', 'show_on_home', 'show_on_categories', 'order')
    list_editable = ('show_on_home', 'show_on_categories', 'order')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name',)


@admin.register(ServiceProvider)
class ServiceProviderAdmin(admin.ModelAdmin):
    list_display = ('name', 'display_category', 'city', 'rating', 'is_verified', 'is_featured', 'is_approved')
    list_filter = ('city', 'is_verified', 'is_featured', 'is_approved')
    search_fields = ('name', 'city', 'email', 'phone')


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'provider', 'city', 'price', 'rating', 'is_verified')
    list_filter = ('category', 'city', 'is_verified')
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ('title', 'provider__name', 'city')


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('author_name', 'service', 'rating', 'date_label', 'created_at')
    list_filter = ('rating',)
    search_fields = ('author_name', 'comment')


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer_name', 'package_name', 'service_date', 'time_slot', 'city', 'payment_method', 'status', 'created_at')
    list_filter = ('status', 'city', 'payment_method')
    list_editable = ('status',)
    search_fields = ('customer_name', 'customer_phone', 'package_name', 'address')


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'subject', 'created_at')
    list_filter = ('subject',)
    search_fields = ('full_name', 'email', 'message')
