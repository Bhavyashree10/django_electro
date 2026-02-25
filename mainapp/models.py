from django.db import models
from django.utils import timezone

class Appointment(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone_number = models.CharField(max_length=15)
    address = models.TextField(blank=True, null=True)
    city = models.CharField(max_length=50, blank=True, null=True)
    state = models.CharField(max_length=50, blank=True, null=True)
    pin_code = models.CharField(max_length=10, blank=True, null=True)
    request_type = models.CharField(max_length=100, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    appointment_date = models.DateField(default=timezone.now, blank=True, null=True)
    service_status = models.CharField(max_length=30, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.request_type})"
    


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()

    def _str_(self):
        return self.name
    
    
class Review(models.Model):
    name = models.CharField(max_length=100, default='Anonymous')
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    def _str_(self):
        return f"{self.name} - {self.created_at}"