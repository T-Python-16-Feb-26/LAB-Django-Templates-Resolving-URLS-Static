from django.urls import path
from . import views

urlpatterns = [
    # تأكد أن الاسم مطابق لما كتبته في الـ HTML
    path('', views.home_view, name='home_view'), 
    path('terms/', views.terms_view, name='terms_view'),
]