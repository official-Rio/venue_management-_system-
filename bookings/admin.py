from django.contrib import admin
from .models import Booking


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['venue', 'user', 'booking_date', 'status', 'created_at']
    list_filter = ['status', 'created_at', 'booking_date']
    search_fields = ['user__username', 'user__email', 'venue__name']
    readonly_fields = ['created_at', 'user', 'venue', 'booking_date']
    fieldsets = (
        ('Booking Information', {
            'fields': ('user', 'venue', 'booking_date')
        }),
        ('Status & Feedback', {
            'fields': ('status', 'admin_feedback'),
            'description': 'Update the status and add feedback for the user'
        }),
        ('Timestamps', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )
    list_per_page = 20
    ordering = ['-created_at']

    def save_model(self, request, obj, form, change):
        """Show status change confirmation"""
        super().save_model(request, obj, form, change)
        if change and 'status' in form.changed_data:
            self.message_user(request, f'Booking status updated to "{obj.get_status_display()}"')
