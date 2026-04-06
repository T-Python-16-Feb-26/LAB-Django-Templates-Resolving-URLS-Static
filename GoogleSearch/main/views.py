from django.shortcuts import render ,redirect
from django.http import HttpResponse,HttpRequest
# Create your views here.

def home_view(request:HttpRequest):
    return render(request,'main/home_page.html')

def terms_view(request:HttpRequest):
    return render(request,'main/terms_page.html')

def mode_view(request:HttpRequest ,mode):

    response = redirect(request.GET.get('next','/'))
    if mode == 'dark':
        response.set_cookie('mode','dark',max_age=60*60*24)
    elif mode == 'light':
        response.set_cookie('mode','light',max_age=60*60*24)
    return response