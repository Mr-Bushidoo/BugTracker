from django.urls import path

from . import views

urlpatterns = [
    path("", views.HomeView.as_view(), name="home"),
    path("bugs/", views.BugListView.as_view(), name="bug_list"),
    path("bugs/new/", views.BugCreateView.as_view(), name="bug_create"),
    path("bugs/<int:pk>/", views.BugDetailView.as_view(), name="bug_detail"),
    path("bugs/<int:pk>/edit/", views.BugUpdateView.as_view(), name="bug_update"),
    path("bugs/<int:pk>/delete/", views.BugDeleteView.as_view(), name="bug_delete"),
]
