from django.contrib import admin

from .models import Bug, Project


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("name",)


@admin.register(Bug)
class BugAdmin(admin.ModelAdmin):
    list_display = ("title", "project", "assigned_to", "priority", "status", "created_at")
    list_filter = ("status", "priority", "project")
