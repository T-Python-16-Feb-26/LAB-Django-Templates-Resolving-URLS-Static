from django.shortcuts import render ,redirect
from django.http import HttpRequest, HttpResponse
from urllib.parse import urlencode
# Create your views here.

def home_view(request:HttpRequest):
    query = request.GET.get('q','').strip()
    

    if query:
        result = urlencode({"q": query})
        google_url = "https://www.google.com/search?" + result

        return redirect(google_url)
    
    return render(request, 'main/home_view.html')

def tos_view(request:HttpRequest):
    
    return render(request, 'main/tos_view.html')