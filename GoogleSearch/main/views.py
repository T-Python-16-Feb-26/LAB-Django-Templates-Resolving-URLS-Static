from django.shortcuts import render ,redirect
from django.http import HttpRequest, HttpResponse

# Create your views here.

def home_view(request:HttpRequest):

    return render(request,'main/index.html')


def terms_view(request:HttpRequest):
    
    return render(request,'main/terms.html')


def mode_view(request:HttpRequest,mode):

    response = redirect(request.GET.get("next", "/"))

    if mode == "light":
        response.set_cookie("mode", "light", max_age=60*60*24*7)

    elif mode == "dark":
        response.set_cookie("mode", "dark", max_age=60*60*24*7)


    return response