from django import forms

from .models import Bug


class BugForm(forms.ModelForm):
    class Meta:
        model = Bug
        fields = ["title", "description", "project", "assigned_to", "priority", "status", "screenshot"]
