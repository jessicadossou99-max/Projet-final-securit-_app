from django.contrib.auth.views import redirect_to_login
from django.shortcuts import redirect
from django.urls import reverse
from django.views.generic import TemplateView

from .permissions import is_administrator


class HomePageView(TemplateView):
    template_name = "cv/home.html"

    def dispatch(self, request, *args, **kwargs):
        """Reserve the personal CV to the administrator account only."""
        if not request.user.is_authenticated:
            return redirect_to_login(request.get_full_path())
        if not is_administrator(request.user):
            return redirect(reverse("incidents:list"))
        return super().dispatch(request, *args, **kwargs)
