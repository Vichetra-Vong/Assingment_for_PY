from django.shortcuts import render
from . import data


def index(request):
    context = {
        "categories": data.POPULAR_CATEGORIES,
        "providers": data.FEATURED_PROVIDERS,
        "benefits": data.HOME_BENEFITS,
    }
    return render(request, "index.html", context)


def about(request):
    context = {
        "features": data.ABOUT_FEATURES,
        "stats": data.ABOUT_STATS,
        "team_members": data.TEAM_MEMBERS,
    }
    return render(request, "about.html", context)


def contact(request):
    context = {"faqs": data.get_contact_faqs()}
    return render(request, "contact.html", context)


def categories(request):
    context = {"categories": data.SERVICE_CATEGORIES}
    return render(request, "categories.html", context)


def search(request):
    context = {"services": data.SERVICE_LISTINGS}
    return render(request, "search.html", context)


def services(request):
    return search(request)


def service_detail(request):
    context = {
        "included_items": data.INCLUDED_ITEMS,
        "steps": data.SERVICE_PROCESS_STEPS,
        "price_plans": data.PRICING_PACKAGES,
        "faqs": data.SERVICE_FAQS,
        "reviews": data.CUSTOMER_REVIEWS,
    }
    return render(request, "service-detail.html", context)


def booking(request):
    return render(request, "booking.html")


def provider(request):
    context = {
        "benefits": data.PROVIDER_PERKS,
        "steps": data.ONBOARDING_STEPS,
        "providers": data.PROVIDER_SPOTLIGHTS,
    }
    return render(request, "provider.html", context)


def login(request):
    return render(request, "login.html")


def register(request):
    return render(request, "register.html")


def error(request, exception=None):
    status_code = 404 if exception is not None else 200
    return render(request, "error.html", status=status_code)
