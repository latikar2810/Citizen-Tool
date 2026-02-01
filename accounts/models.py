from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class  Profile(models.Model):
    ROLE_CHOICES=[
        ('Citizen', 'Citizen'),
        ('Admin','Admin'),
    ]
    user= models.OneToOneField(User, on_delete=models.CASCADE)
    role= models.CharField(max_length=50, choices=ROLE_CHOICES, default='Citizen')
    phone_number= models.CharField(max_length=15, blank=True)
    profile_image=models.ImageField(upload_to='profile_images/', blank=True)
    
    def __str__(self):
        return self.user.username
    