from django.db import models


class Venue(models.Model):
    """Venue model for managing available venues"""
    name = models.CharField(max_length=255)
    description = models.TextField()
    location = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    available_from = models.DateTimeField()
    available_to = models.DateTimeField()
    image_url = models.URLField(max_length=500, blank=True, null=True, help_text="URL to venue image")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['-created_at']
