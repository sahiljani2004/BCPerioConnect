from django.shortcuts import render

def records_home(request):
    return render(request, 'shared/coming_soon.html', {'section': 'Patient records'})
