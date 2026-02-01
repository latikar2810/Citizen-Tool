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