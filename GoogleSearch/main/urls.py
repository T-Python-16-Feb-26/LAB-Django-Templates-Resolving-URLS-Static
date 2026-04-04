from django.urls import path
from . import views 

app_name = 'main'

urlpatterns = [
    path('', views.base_view, name='base_view'),
    path('home/', views.home_view, name='home_view'),
    path('terms/', views.terms_view, name='terms_view'),
]