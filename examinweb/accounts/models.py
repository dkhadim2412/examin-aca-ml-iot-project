from django.db import models
from django.contrib.auth.models import User


class Candidat(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    photo = models.ImageField(upload_to="photos/", blank=True)
    identified = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.user.first_name} {self.user.last_name}"
    
class Organisateur(models.Model):
    name = models.CharField(max_length=300, blank=False, null=False, unique=True)
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    logo = models.ImageField(upload_to="logos/", blank=True)
    description = models.TextField()
    
    def __str__(self):
        return self.name
