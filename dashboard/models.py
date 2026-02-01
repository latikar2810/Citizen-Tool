from django.db import models
from django.contrib.auth.models import User
from issues.models import Issue
from django.db.models import Q
# Create your models here.

class IssueStatusLog(models.Model):
    issue = models.ForeignKey(Issue, on_delete=models.CASCADE)
    updated_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        limit_choices_to=
            Q(is_superuser=True) |
            Q(groups__name__in=[
                'RoadAuthority',
                'DevelopmentAuthority',
                'EnvironmentAuthority'
            ])
    )
    old_status = models.CharField(max_length=50)
    new_status = models.CharField(max_length=50)
    remark=models.TextField(blank=True)
    updated_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.issue.title}-{self.new_status} by {self.updated_by.username} on {self.updated_at.strftime('%Y-%m-%d %H:%M:%S')}"
