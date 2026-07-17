import os
from django.conf import settings
from django.shortcuts import render
from django.urls import path, re_path
from django.views.static import serve
from django.core.wsgi import get_wsgi_application

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FORCE_SCRIPT_NAME = os.environ.get("FORCE_SCRIPT_NAME", "")

# Configure Django settings
settings_kwargs = {
    "DEBUG": True,
    "SECRET_KEY": "django-insecure-dummy-key-for-shinyproxy-demo",
    "ROOT_URLCONF": __name__,
    "TEMPLATES": [
        {
            "BACKEND": "django.template.backends.django.DjangoTemplates",
            "DIRS": [os.path.join(BASE_DIR, "templates")],
        },
    ],
}

if FORCE_SCRIPT_NAME:
    settings_kwargs["FORCE_SCRIPT_NAME"] = FORCE_SCRIPT_NAME
    settings_kwargs["STATIC_URL"] = f"{FORCE_SCRIPT_NAME}/static/"
else:
    settings_kwargs["STATIC_URL"] = "/static/"

settings.configure(**settings_kwargs)


# View definitions
def index_view(request):
    return render(request, "index.html")


def hello_view(request):
    name = request.GET.get("name", "Guest")
    return render(request, "hello.html", {"name": name})


# URL Routing patterns
urlpatterns = [
    path("", index_view, name="index"),
    path("hello/", hello_view, name="hello"),
    re_path(
        r"^static/(?P<path>.*)$",
        serve,
        {"document_root": os.path.join(BASE_DIR, "static")},
    ),
]

application = get_wsgi_application()

if __name__ == "__main__":
    from django.core.management import execute_from_command_line

    execute_from_command_line()