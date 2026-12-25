from django.shortcuts import render
from .models import Treatment

def treatment_list(request):
    return render(request, 'treatments/list.html', {'treatments': Treatment.objects.filter(is_active=True)})
