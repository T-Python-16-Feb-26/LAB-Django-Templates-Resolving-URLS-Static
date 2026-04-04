from django.shortcuts import render
from django.http import HttpRequest,HttpResponse

# Create your views here.

def home_view(request:HttpRequest) :
    return render(request ,'home.html')
    

def terms_view(request:HttpRequest) :
    return render(request ,'terms.html')
    