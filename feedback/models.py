# In feedback/models.py
from django.db import models

class Submission(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=10)
    assembly_constituency = models.CharField(max_length=100, default='N/A')
    question = models.TextField()
    answer = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.phone}"