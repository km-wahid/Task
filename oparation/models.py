from django.db import models

# Create your models here.
class Task(models.Model):
    title = models.CharField(max_length=155)
    description = models.TextField(max_length=155)
    is_complete = models.BooleanField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    