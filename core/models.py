from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Resume(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    file = models.FileField(upload_to='resumes/')
    created_at=models.DateTimeField(auto_now_add=True)
    extracted_text = models.TextField(blank=True)
    skills = models.TextField(blank=True)
    score = models.FloatField(null=True, blank=True)

    def __str__(self):
        return f"{self.user.username} - {self.file.name}"
