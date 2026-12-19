"""
URL configuration for My_ass project.
"""
from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('categories/', views.categories, name='categories'),
    path('services/', views.services, name='services'),
    path('service_detail/', views.service_detail, name='service_detail'),
    path('service-detail/', views.service_detail, name='service_detail_slug'),
    path('booking/', views.booking, name='booking'),
    path('login/', views.login, name='login'),
    path('register/', views.register, name='register'),
    path('search/', views.search, name='search'),
    path('provider/', views.provider, name='provider'),
    path('error/', views.error, name='error'),
]

handler404 = 'My_ass.views.error'
