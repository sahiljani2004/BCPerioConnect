from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from .forms import AppointmentRequestForm

@login_required
def request_appointment(request):
    if request.method == "POST":
        form = AppointmentRequestForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.patient = request.user
            appointment.save()
            return redirect("core:home")
    else:
        form = AppointmentRequestForm()
    return render(request, "appointments/request.html", {"form": form})
