from django.contrib import messages
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.models import User
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from . import ui_data
from .models import (
    Booking,
    Category,
    ContactMessage,
    Service,
    ServiceProvider,
)


def index(request):
    home_categories = Category.objects.filter(show_on_home=True)[:8]
    featured_providers = ServiceProvider.objects.filter(
        is_approved=True, is_featured=True
    )[:3]
    return render(
        request,
        'index.html',
        {
            'home_categories': home_categories,
            'featured_providers': featured_providers,
            'benefits': ui_data.HOME_BENEFITS,
        },
    )


def about(request):
    return render(
        request,
        'about.html',
        {
            'features': ui_data.ABOUT_FEATURES,
            'stats': ui_data.ABOUT_STATS,
            'team_members': ui_data.TEAM_MEMBERS,
        },
    )


def categories(request):
    all_categories = Category.objects.filter(show_on_categories=True)
    return render(
        request,
        'categories.html',
        {'categories': all_categories},
    )


def search(request):
    qs = Service.objects.select_related('category', 'provider').all()

    service_query = request.GET.get('service', '').strip()
    location_query = request.GET.get('location', '').strip()
    sort_by = request.GET.get('sort', 'recommended').strip()

    if sort_by == 'rating':
        qs = qs.order_by('-rating', '-reviews_count')
    elif sort_by == 'price-low':
        qs = qs.order_by('price')
    elif sort_by == 'price-high':
        qs = qs.order_by('-price')

    return render(
        request,
        'search.html',
        {
            'services': qs,
            'service_query': service_query,
            'location_query': location_query,
            'sort_by': sort_by,
        },
    )


def services(request):
    return search(request)


def service_detail(request, slug=None):
    if slug:
        service = get_object_or_404(
            Service.objects.select_related('category', 'provider'),
            slug=slug,
        )
    else:
        service = (
            Service.objects.select_related('category', 'provider').first()
        )
    reviews = service.reviews.all() if service else []
    return render(
        request,
        'service-detail.html',
        {
            'service': service,
            'reviews': reviews,
            'included_items': ui_data.INCLUDED_ITEMS,
            'steps': ui_data.SERVICE_PROCESS_STEPS,
            'price_plans': ui_data.PRICING_PLANS,
            'faqs': ui_data.SERVICE_FAQS,
        },
    )


def booking(request):
    if request.method == 'POST':
        package_name = request.POST.get('package', '').strip()
        service_date = request.POST.get('date', '').strip()
        time_slot = request.POST.get('time', '').strip()
        customer_name = request.POST.get('customer_name', '').strip()
        customer_phone = request.POST.get('customer_phone', '').strip()
        city = request.POST.get('city', '').strip()
        district = request.POST.get('district', '').strip()
        address = request.POST.get('address', '').strip()
        notes = request.POST.get('notes', '').strip()
        payment_method = request.POST.get('payment_method', 'Cash After Service').strip()

        if not all([package_name, service_date, time_slot, customer_name, customer_phone, city, address]):
            messages.error(request, 'Please fill in all required booking fields.')
        else:
            new_booking = Booking.objects.create(
                user=request.user if request.user.is_authenticated else None,
                package_name=package_name,
                service_date=service_date,
                time_slot=time_slot,
                customer_name=customer_name,
                customer_phone=customer_phone,
                city=city,
                district=district,
                address=address,
                notes=notes,
                payment_method=payment_method,
            )
            messages.success(
                request,
                f'Booking #{new_booking.pk} confirmed for {customer_name} on {service_date} ({time_slot})!',
            )
            return redirect('booking')

    recent_bookings = (
        Booking.objects.filter(user=request.user)[:5]
        if request.user.is_authenticated
        else []
    )
    return render(
        request,
        'booking.html',
        {'recent_bookings': recent_bookings},
    )


def provider(request):
    if request.method == 'POST':
        full_name = request.POST.get('full_name', '').strip()
        phone = request.POST.get('phone', '').strip()
        email = request.POST.get('email', '').strip()
        city = request.POST.get('city', 'Phnom Penh').strip()
        category_name = request.POST.get('category', '').strip()
        experience = request.POST.get('experience', '').strip()
        starting_rate_raw = request.POST.get('starting_rate', '15').strip()
        bio = request.POST.get('bio', '').strip()

        if not all([full_name, phone, city, category_name]):
            messages.error(request, 'Please fill in all required provider application fields.')
        else:
            try:
                starting_rate = max(1, float(starting_rate_raw or 15))
            except ValueError:
                starting_rate = 15
            matched_category = Category.objects.filter(name__iexact=category_name).first()
            ServiceProvider.objects.create(
                name=full_name,
                category=matched_category,
                category_name=category_name,
                city=city,
                phone=phone,
                email=email,
                experience=experience,
                starting_rate=starting_rate,
                bio=bio,
                is_verified=False,
                is_featured=False,
                is_approved=False,
            )
            messages.success(
                request,
                f'Thank you, {full_name}! Your provider application has been submitted for review.',
            )
            return redirect('provider')

    spotlight_providers = ServiceProvider.objects.filter(is_approved=True)[:3]
    return render(
        request,
        'provider.html',
        {
            'spotlight_providers': spotlight_providers,
            'benefits': ui_data.PROVIDER_BENEFITS,
            'steps': ui_data.PROVIDER_STEPS,
            'providers': ui_data.PROVIDER_STORIES,
        },
    )


def contact(request):
    if request.method == 'POST':
        full_name = request.POST.get('full_name', '').strip()
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone', '').strip()
        subject = request.POST.get('subject', 'General Inquiry').strip()
        message_text = request.POST.get('message', '').strip()

        if not all([full_name, email, message_text]):
            messages.error(request, 'Please complete your name, email, and message.')
        else:
            ContactMessage.objects.create(
                full_name=full_name,
                email=email,
                phone=phone,
                subject=subject,
                message=message_text,
            )
            messages.success(
                request,
                f'Thank you, {full_name}! Your message has been received and our team will reply soon.',
            )
            return redirect('contact')

    return render(
        request,
        'contact.html',
        {'faqs': ui_data.get_contact_faqs()},
    )


def login_view(request):
    if request.method == 'POST':
        identifier = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')

        user = authenticate(request, username=identifier, password=password)
        if user is None and '@' in identifier:
            matched = User.objects.filter(email__iexact=identifier).first()
            if matched:
                user = authenticate(request, username=matched.username, password=password)

        if user is not None:
            auth_login(request, user)
            messages.success(request, f'Welcome back, {user.first_name or user.username}!')
            return redirect('index')
        messages.error(request, 'Invalid username/email or password.')

    return render(request, 'login.html')


def register_view(request):
    if request.method == 'POST':
        fullname = request.POST.get('fullname', '').strip()
        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')

        if not all([fullname, email, password, confirm_password]):
            messages.error(request, 'Please fill in all required registration fields.')
        elif password != confirm_password:
            messages.error(request, 'Passwords do not match.')
        elif len(password) < 6:
            messages.error(request, 'Password must be at least 6 characters long.')
        elif User.objects.filter(Q(username__iexact=email) | Q(email__iexact=email)).exists():
            messages.error(request, 'An account with this email already exists.')
        else:
            parts = fullname.split(None, 1)
            first_name = parts[0]
            last_name = parts[1] if len(parts) > 1 else ''
            User.objects.create_user(
                username=email,
                email=email,
                password=password,
                first_name=first_name,
                last_name=last_name,
            )
            messages.success(request, 'Account created successfully! Please log in.')
            return redirect('login')

    return render(request, 'register.html')


def logout_view(request):
    auth_logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('index')


def error(request):
    return render(request, 'error.html')


def custom_404(request, exception=None):
    return render(request, 'error.html', status=404)
