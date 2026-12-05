from django.shortcuts import render

# Create your views here.
from main.models import Experience


def show_main(request):
    context = {
        "name": "Abraham Imanuel Kaloh",
        "npm": "2506554890",
        "study_program": "S1 Kls Internasional Ilmu Komputer",
        "bio": (
            "2nd year CS student at Universitas Indonesia interested "
            "in software development and education."
        ),
    }
    return render(request, "index.html", context)


def show_experience(request):
    context = {
        "name": "Abraham Imanuel Kaloh",
        "experience_list": Experience.objects.all(),
    }
    return render(request, "experience.html", context)