from django.shortcuts import render

def referrals_home(request):
    return render(request, 'shared/coming_soon.html', {'section': 'Referrals'})
