from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('categories/', views.categories, name='categories'),
    path('services/', views.services, name='services'),
    path('service_detail/', views.service_detail, name='service_detail'),
    path('service-detail/', views.service_detail, name='service_detail_hyphen'),
    path('service_detail/<slug:slug>/', views.service_detail, name='service_detail_slug'),
    path('booking/', views.booking, name='booking'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('search/', views.search, name='search'),
    path('provider/', views.provider, name='provider'),
    path('error/', views.error, name='error'),
]
