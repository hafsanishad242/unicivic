from django.db import models
from django.utils.timezone import now

class IssueReport(models.Model):
    CATEGORY_CHOICES = [
        ('road', 'Road Damage'),
        ('garbage', 'Garbage Dumping'),
        ('water', 'Water Leakage'),
        ('electricity', 'Electricity Issue'),
        ('other', 'Other'),
    ]

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('resolved', 'Resolved'),
    ]

    description = models.TextField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    latitude = models.FloatField(default=0.0)  # ✅ Added default value
    longitude = models.FloatField(default=0.0)  # ✅ Added default value
    image = models.ImageField(upload_to='reports/', blank=True, null=True)
    reported_at = models.DateTimeField(default=now)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')

    def __str__(self):
        return f"{self.category} - {self.description[:30]}"
