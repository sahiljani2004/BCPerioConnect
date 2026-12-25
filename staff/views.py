from django.shortcuts import render

def staff_home(request):
    return render(request, 'shared/coming_soon.html', {'section': 'Staff'})
