from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Category(models.Model):
    CATEGORY_TYPE=[
        ('Environment', 'Environment'),
        ('Development','Development'),
    ]
    name = models.CharField(max_length=100)
    type = models.CharField(max_length=50, choices=CATEGORY_TYPE)
    description= models.TextField(blank=True)
    
    def __str__(self):
        return f"{self.name} ({self.type})"
    
class Issue(models.Model):
    STATUS_CHOICES=[
        ('Pending', 'Pending'),
        ('In Progress','In Progress'),
        ('Resolved','Resolved'),
    ]
    title= models.CharField(max_length=200)
    description= models.TextField()
    category= models.ForeignKey(Category, on_delete=models.CASCADE )
    image= models.ImageField(upload_to='issue_images/')
    location= models.CharField(max_length=255)
    latitude= models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude= models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    status= models.CharField(max_length=50, choices=STATUS_CHOICES, default='Pending')
    resolution_image = models.ImageField(
        upload_to='resolution_images/',
        null=True,
        blank=True
    )

    resolved_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='resolved_issues'
    )

    resolved_at = models.DateTimeField(
        null=True,
        blank=True
    )

    user_approved = models.BooleanField(
        default=False
    )
    created_at= models.DateTimeField(auto_now_add=True)
    
    reported_by=models.ForeignKey(User, on_delete=models.CASCADE, related_name='reported_issues')
    
    def __str__(self):
        return self.title
    
class IssueImage(models.Model):
    issue= models.ForeignKey(Issue, on_delete=models.CASCADE, related_name='images')
    image= models.ImageField(upload_to='issue_additional_images/')
    uploaded_at= models.DateTimeField(auto_now_add=True)    