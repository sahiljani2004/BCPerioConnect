from django.shortcuts import render


def home(request):
    return render(request, "core/home.html")


def about(request):
    return render(request, "core/about.html")


def periodontal_services(request):
    return render(request, "core/periodontal_services.html")


def dental_implants(request):
    return render(request, "core/dental_implants.html")


def treatment_information(request):
    return render(request, "core/treatment_information.html")


def contact(request):
    return render(request, "core/contact.html")


def patient_information(request):
    return render(request, "core/patient_information.html")
