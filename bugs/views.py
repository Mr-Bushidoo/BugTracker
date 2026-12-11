from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, TemplateView, UpdateView

from .forms import BugForm
from .models import Bug


class HomeView(TemplateView):
    """Home page: short intro and a few counts."""

    template_name = "home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["total_bugs"] = Bug.objects.count()
        context["open_bugs"] = Bug.objects.filter(status="open").count()
        context["fixed_bugs"] = Bug.objects.filter(status="fixed").count()
        return context


# ---- CRUD for Bug ----

class BugListView(ListView):          # Read (list page)
    model = Bug
    template_name = "bugs/bug_list.html"
    context_object_name = "bugs"


class BugDetailView(DetailView):      # Read (detail page)
    model = Bug
    template_name = "bugs/bug_detail.html"
    context_object_name = "bug"


class BugCreateView(CreateView):      # Create (form page)
    model = Bug
    form_class = BugForm
    template_name = "bugs/bug_form.html"


class BugUpdateView(UpdateView):      # Update (same form page)
    model = Bug
    form_class = BugForm
    template_name = "bugs/bug_form.html"


class BugDeleteView(DeleteView):      # Delete
    model = Bug
    template_name = "bugs/bug_confirm_delete.html"
    success_url = reverse_lazy("bug_list")
