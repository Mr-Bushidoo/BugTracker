from django.db import models
from django.urls import reverse

from accounts.models import Developer


class Project(models.Model):
    """A software project that bugs belong to."""

    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Bug(models.Model):
    """A bug reported in a project. This is the main model with full CRUD."""

    PRIORITY_CHOICES = [
        ("low", "Low"),
        ("medium", "Medium"),
        ("high", "High"),
    ]
    STATUS_CHOICES = [
        ("open", "Open"),
        ("in_progress", "In Progress"),
        ("fixed", "Fixed"),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default="medium")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="open")
    screenshot = models.ImageField(upload_to="screenshots/", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    # ForeignKey 1: every bug belongs to one project
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="bugs")
    # ForeignKey 2: a bug can be assigned to one developer
    assigned_to = models.ForeignKey(
        Developer, on_delete=models.SET_NULL, null=True, blank=True, related_name="bugs"
    )

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("bug_detail", args=[self.pk])
