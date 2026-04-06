from django.shortcuts import render


def home_view(request):
    return render(request, 'index.html')

def terms_view(request):
    return render(request, 'terms.html')

