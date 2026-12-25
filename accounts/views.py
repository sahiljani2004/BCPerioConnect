from django.contrib import messages
from django.shortcuts import redirect, render
from .forms import PatientRegistrationForm

def register(request):
    if request.method == "POST":
        form = PatientRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Your patient account has been created. You can now sign in.")
            return redirect("core:home")
    else:
        form = PatientRegistrationForm()
    return render(request, "accounts/register.html", {"form": form})
