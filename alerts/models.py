from django.db import models
from django.contrib.auth.models import User

class Alert(models.Model):
    STATUS_CHOICES = [
        ('open', 'Abierta'),
        ('in_progress', 'En proceso'),
        ('closed', 'Cerrada'),
    ]
    title = models.CharField(max_length=120)
    description = models.TextField(blank=True)
    lat = models.DecimalField(max_digits=9, decimal_places=6)
    lng = models.DecimalField(max_digits=9, decimal_places=6)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='open')
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='alerts')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.lat}, {self.lng})"
