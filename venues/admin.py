from django.contrib import admin
from .models import Venue


@admin.register(Venue)
class VenueAdmin(admin.ModelAdmin):
    list_display = ['name', 'location', 'price', 'available_from', 'available_to', 'created_at']
    list_filter = ['created_at', 'available_from', 'available_to', 'price']
    search_fields = ['name', 'location', 'description']
    readonly_fields = ['created_at']
    fieldsets = (
        ('Venue Information', {
            'fields': ('name', 'location', 'description')
        }),
        ('Pricing & Availability', {
            'fields': ('price', 'available_from', 'available_to')
        }),
        ('Image', {
            'fields': ('image_url',),
            'description': 'Provide a full URL to the venue image (e.g., https://images.unsplash.com/...)'
        }),
        ('Timestamps', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )
    
    def save_model(self, request, obj, form, change):
        """Override to show save confirmation"""
        super().save_model(request, obj, form, change)
        if change:
            self.message_user(request, f'Venue "{obj.name}" updated successfully! Changes are live.')
        else:
            self.message_user(request, f'Venue "{obj.name}" created successfully!')

    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'location', 'description')
        }),
        ('Pricing & Availability', {
            'fields': ('price', 'available_from', 'available_to')
        }),
        ('Timestamps', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )
