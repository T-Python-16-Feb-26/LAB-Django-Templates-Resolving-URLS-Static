from django.urls import path
from core import views

urlpatterns = [
    path('', views.show_main_page, name='home'),
    path('search/', views.search, name='search'),
    path('terms/', views.terms, name='terms'),
]