from django.db import models
from django.contrib.auth.models import User

class Event(models.Model):
    title = models.CharField(max_length=200)  # Title of the event
    description = models.TextField()  # Detailed description
    date = models.DateField()  # Date of the event
    time = models.TimeField()  # Time of the event
    location = models.CharField(max_length=300)  # Venue or location
    price = models.DecimalField(max_digits=10, decimal_places=2)  # Price per ticket
    image = models.ImageField(upload_to='event_images/', blank=True, null=True)  # Optional image

    def __str__(self):
        return self.title

class Booking(models.Model):
    STATUS_CHOICES = [
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
        ('pending', 'Pending'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)  # User who booked
    event = models.ForeignKey(Event, on_delete=models.CASCADE)  # Event booked
    booking_date = models.DateTimeField(auto_now_add=True)  # When booking was made
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')  # Booking status

    def __str__(self):
        return f"{self.user.username} - {self.event.title}"