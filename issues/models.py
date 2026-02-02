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
    # Volunteer / authority on-site verification before work starts
    is_verified = models.BooleanField(
        default=False,
        help_text="Set to True when an authority volunteer has verified the issue on-site."
    )
    verified_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='verified_issues',
        help_text="Authority user who verified this issue on-site."
    )
    verified_at = models.DateTimeField(
        null=True,
        blank=True,
        help_text="Date and time when the issue was verified on-site."
    )
    # Extra volunteer information (name and which authority they belong to)
    volunteer_name = models.CharField(
        max_length=100,
        blank=True,
        help_text="Name of the volunteer who verified this issue."
    )
    VOLUNTEER_AUTHORITY_CHOICES = [
        ('Development', 'Development'),
        ('Environment', 'Environment'),
    ]
    volunteer_authority = models.CharField(
        max_length=50,
        choices=VOLUNTEER_AUTHORITY_CHOICES,
        blank=True,
        help_text="Which authority this volunteer belongs to."
    )
    volunteer_phone = models.CharField(
        max_length=20,
        blank=True,
        help_text="Phone number of the volunteer who verified this issue."
    )
    # Whether authority has sent this issue to volunteers for on-site verification
    send_to_volunteer = models.BooleanField(
        default=False,
        help_text="Marked by authority/admin to request volunteer verification."
    )
    created_at= models.DateTimeField(auto_now_add=True)
    
    reported_by=models.ForeignKey(User, on_delete=models.CASCADE, related_name='reported_issues')
    
    def __str__(self):
        return self.title
    
class IssueImage(models.Model):
    issue= models.ForeignKey(Issue, on_delete=models.CASCADE, related_name='images')
    image= models.ImageField(upload_to='issue_additional_images/')
    uploaded_at= models.DateTimeField(auto_now_add=True)    