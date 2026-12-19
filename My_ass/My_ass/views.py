from django.shortcuts import render


def index(request):
    return render(request, 'index.html')


def about(request):
    return render(request, 'about.html')


def contact(request):
    return render(request, 'contact.html')


def categories(request):
    return render(request, 'categories.html')


def services(request):
    return render(request, 'search.html')


def service_detail(request):
    return render(request, 'service-detail.html')


def booking(request):
    return render(request, 'booking.html')


def provider(request):
    return render(request, 'provider.html')


def search(request):
    return render(request, 'search.html')


def login(request):
    return render(request, 'login.html')


def register(request):
    return render(request, 'register.html')


def error(request):
    return render(request, 'error.html')
