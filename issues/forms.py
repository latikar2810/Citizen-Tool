from .models import Issue
from django import forms

class IssueForm(forms.ModelForm):
    class Meta:
        model = Issue
        fields = ['title', 
                  'description', 
                  'category', 
                  'location',
                  'latitude',
                  'longitude',
                  'image',
                  ]
        
        
class AuthorityIssueUpdateForm(forms.ModelForm):
    class Meta:
        model = Issue
        fields = [
            'status',
            'resolution_image',
        ]

    def clean(self):
        cleaned_data = super().clean()
        status = cleaned_data.get('status')
        resolution_image = cleaned_data.get('resolution_image')

        # 🚨 Enforce image when status is Resolved
        if status == 'Resolved' and not resolution_image:
            raise forms.ValidationError(
                "Resolution image is required when marking issue as Resolved."
            )

        # 🚨 Do not allow moving to In Progress or Resolved unless issue was verified
        # by a volunteer/authority on-site.
        instance = self.instance
        if status in ['In Progress', 'Resolved'] and instance and not getattr(instance, 'is_verified', False):
            raise forms.ValidationError(
                "This issue must first be verified on-site by a volunteer before work can start."
            )

        return cleaned_data
        
class IssueStatusForm(forms.ModelForm):
    class Meta:
        model = Issue
        fields = ['status', 'resolution_image']

    def clean(self):
        cleaned_data = super().clean()
        status = cleaned_data.get('status')
        image = cleaned_data.get('resolution_image')

        if status == 'Resolved' and not image:
            raise forms.ValidationError(
                "Resolution image is required when marking issue as Resolved."
            )

        return cleaned_data        


class VolunteerLoginForm(forms.Form):
    """Simple login form for the separate Volunteer tab."""
    username = forms.CharField(label="Username", max_length=150)
    password = forms.CharField(label="Password", widget=forms.PasswordInput)


class VolunteerVerifyForm(forms.Form):
    """Form filled by the volunteer on-site when verifying an issue."""
    name = forms.CharField(label="Volunteer Name", max_length=100)
    phone = forms.CharField(label="Phone Number", max_length=20)

    def clean_phone(self):
        phone = self.cleaned_data.get('phone', '').strip()

        # Allow only digits and require exactly 10 digits
        if not phone.isdigit() or len(phone) != 10:
            raise forms.ValidationError(
                "Please enter a valid 10-digit phone number (digits only)."
            )

        return phone