from django.shortcuts import render
from django.http import HttpRequest, HttpResponse

# Create your views here.

def home_view(request:HttpRequest):
    
    return render(request, 'main/home_view.html')

def tos_view(request:HttpRequest):
    
    return render(request, 'main/tos_view.html')