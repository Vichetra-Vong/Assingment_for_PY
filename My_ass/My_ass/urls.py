"""
URL configuration for My_ass project.
"""
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('services.urls')),
]

handler404 = 'services.views.custom_404'
