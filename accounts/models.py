from django.db import models


class Developer(models.Model):
    """A team member who can be assigned bugs."""

    ROLE_CHOICES = [
        ("frontend", "Frontend"),
        ("backend", "Backend"),
        ("tester", "Tester"),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)

    def __str__(self):
        return self.name
