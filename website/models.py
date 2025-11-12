# website/models.py
from django.db import models

class ContactSubmission(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    company = models.CharField(max_length=100, blank=True)
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.name} - {self.email}"

class DemoBooking(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    company = models.CharField(max_length=100)
    phone = models.CharField(max_length=20, blank=True)
    team_size = models.CharField(max_length=50)
    message = models.TextField(blank=True)
    booked_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Demo - {self.name}"

class TrialUser(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    company = models.CharField(max_length=100)
    password = models.CharField(max_length=100)  # In real project, use proper auth
    plan = models.CharField(max_length=50, default='starter')
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Trial - {self.name}"