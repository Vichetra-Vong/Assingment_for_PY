"""Structured UI data passed to reusable Django template components."""

from django.urls import reverse

POPULAR_CATEGORIES = [
    {"label": "Electrician", "query": "Electrician", "icon": "asset/icons/electrician.png"},
    {"label": "Plumber", "query": "Plumber", "icon": "asset/icons/plumber.png"},
    {"label": "Computer Repair", "query": "Computer Repair", "icon": "asset/icons/computer-repair.png"},
    {"label": "Air Conditioner", "query": "Air Conditioner", "icon": "asset/icons/air-conditioner.png"},
    {"label": "Home Cleaning", "query": "Home Cleaning", "icon": "asset/icons/home-cleaning.png"},
    {"label": "Painting", "query": "Painting", "icon": "asset/icons/painting.png"},
    {"label": "Construction", "query": "Construction", "icon": "asset/icons/construction.png"},
    {"label": "Appliance Repair", "query": "Appliance Repair", "icon": "asset/icons/appliance.png"},
]

FEATURED_PROVIDERS = [
    {
        "name": "Sokha Ny",
        "category": "Electrician",
        "city": "Phnom Penh",
        "badge": "✓ Verified Professional",
        "rating": "4.9",
        "avatar": "asset/images/naruto.jpg",
    },
    {
        "name": "Vandeth Kem",
        "category": "Plumber",
        "city": "Battambang",
        "badge": "✓ Verified Professional",
        "rating": "4.8",
        "avatar": "asset/images/kakashi.jpg",
    },
    {
        "name": "Srey Pich",
        "category": "Home Cleaning",
        "city": "Phnom Penh",
        "badge": "✓ Verified Professional",
        "rating": "4.9",
        "avatar": "asset/images/sasuke.jpg",
    },
]

HOME_BENEFITS = [
    {
        "title": "Verified Professionals",
        "description": "Every provider is background-checked and verified for quality service.",
        "icon": "asset/icons/verify.png",
    },
    {
        "title": "Transparent Pricing",
        "description": "Clear upfront estimates with no hidden fees or surprises.",
        "icon": "asset/icons/Pricing.png",
    },
    {
        "title": "Customer Reviews",
        "description": "Read real ratings and feedback from customers across Cambodia.",
        "icon": "asset/icons/customer.png",
    },
    {
        "title": "Easy Online Booking",
        "description": "Book trusted local professionals anytime in just a few clicks.",
        "icon": "asset/icons/booking.png",
    },
]

SERVICE_CATEGORIES = [
    {"title": "Electrician", "query": "Electrician", "count": "+45 Providers", "image": "asset/images/categories-image/electrician.jpg"},
    {"title": "Plumber", "query": "Plumber", "count": "+30 Providers", "image": "asset/images/categories-image/plumber.jpg"},
    {"title": "Cleaning", "query": "Cleaning", "count": "+50 Providers", "image": "asset/images/categories-image/cleaning.jpg"},
    {"title": "Computer Repair", "query": "Computer Repair", "count": "+30 Providers", "image": "asset/images/categories-image/computer-repair.jpg"},
    {"title": "Painting", "query": "Painting", "count": "+20 Providers", "image": "asset/images/categories-image/painting.jpg"},
    {"title": "Carpentry", "query": "Carpentry", "count": "+25 Providers", "image": "asset/images/categories-image/carpentry.jpg"},
    {"title": "Tree Trimming", "query": "Tree Trimming", "count": "+25 Providers", "image": "asset/images/categories-image/tree-trimming.jpg"},
    {"title": "Roofing", "query": "Roofing", "count": "+15 Providers", "image": "asset/images/categories-image/roofing.webp"},
]

SERVICE_LISTINGS = [
    {
        "category": "Electrician",
        "verified": True,
        "image": "asset/images/categories-image/electrician.jpg",
        "avatar": "asset/images/naruto.jpg",
        "provider": "Sokha Ny",
        "city": "Phnom Penh",
        "rating": "4.9",
        "reviews": 48,
        "title": "Home Electrical Wiring & Repair",
        "description": "Safe installation, breaker troubleshooting, lighting setup, and emergency electrical repair.",
        "price": 15,
        "package": "standard",
    },
    {
        "category": "Plumber",
        "verified": True,
        "image": "asset/images/categories-image/plumber.jpg",
        "avatar": "asset/images/kakashi.jpg",
        "provider": "Vandeth Kem",
        "city": "Battambang",
        "rating": "4.8",
        "reviews": 36,
        "title": "Pipe Leak & Bathroom Plumbing",
        "description": "Fast leak detection, water pump installation, drain cleaning, and bathroom fixture fitting.",
        "price": 12,
        "package": "plumbing",
    },
    {
        "category": "Cleaning",
        "verified": True,
        "image": "asset/images/categories-image/cleaning.jpg",
        "avatar": "asset/images/sasuke.jpg",
        "provider": "Srey Pich",
        "city": "Phnom Penh",
        "rating": "4.9",
        "reviews": 62,
        "title": "Deep Home & Office Cleaning",
        "description": "Thorough room sanitization, kitchen and bathroom scrubbing, and move-in/move-out cleaning packages.",
        "price": 20,
        "package": "cleaning",
    },
    {
        "category": "Computer Repair",
        "verified": True,
        "image": "asset/images/categories-image/computer-repair.jpg",
        "avatar": "asset/images/naruto.jpg",
        "provider": "Dara Chan",
        "city": "Siem Reap",
        "rating": "4.7",
        "reviews": 29,
        "title": "Laptop & Desktop Troubleshooting",
        "description": "Windows/macOS installation, SSD & RAM upgrades, virus removal, and home Wi-Fi setup.",
        "price": 10,
        "package": "standard",
    },
    {
        "category": "Painting",
        "verified": True,
        "image": "asset/images/categories-image/painting.jpg",
        "avatar": "asset/images/kakashi.jpg",
        "provider": "Rithy Keo",
        "city": "Battambang",
        "rating": "4.8",
        "reviews": 24,
        "title": "Interior & Exterior Wall Painting",
        "description": "Clean surface preparation, waterproof exterior coating, and smooth modern interior finishes.",
        "price": 25,
        "package": "standard",
    },
    {
        "category": "Carpentry",
        "verified": True,
        "image": "asset/images/categories-image/carpentry.jpg",
        "avatar": "asset/images/sasuke.jpg",
        "provider": "Bopha Meas",
        "city": "Kampong Cham",
        "rating": "4.9",
        "reviews": 31,
        "title": "Door, Cabinet & Furniture Repair",
        "description": "Custom shelving, wooden door alignment, cabinet hinge repair, and home woodwork projects.",
        "price": 18,
        "package": "standard",
    },
]

ABOUT_FEATURES = [
    {"css_class": "location", "icon": "asset/icons/location.png", "alt": "location", "title": "The services centers"},
    {"css_class": "communication", "icon": "asset/icons/communication.png", "alt": "communication", "title": "Communications"},
    {"css_class": "mission-card", "icon": "asset/icons/mission-card.png", "alt": "mission-card", "title_html": "Mission &amp; <br /> Vision"},
    {"css_class": "verify", "icon": "asset/icons/verify.png", "alt": "verify", "title": "Verified professionals"},
    {"css_class": "customer", "icon": "asset/icons/customer.png", "alt": "customer", "title": "Customer reviews"},
    {"css_class": "booking", "icon": "asset/icons/booking.png", "alt": "booking", "title": "Easy booking"},
]

ABOUT_STATS = [
    {"number": "500+", "label": "Verified Providers"},
    {"number": "10,000+", "label": "Happy Customers"},
    {"number": "50+", "label": "Service Categories"},
    {"number": "15,000+", "label": "Completed Bookings"},
]

TEAM_MEMBERS = [
    {
        "name": "Jee Yeak",
        "role": "",
        "is_external": True,
        "image": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSLXGt6XvqZ1nKX789_Ykob2cFYRJHj_N0DoVYLHVfPV9ET0iV1BXY_k2Ch&s=10",
    },
    {
        "name": "Mak Dana",
        "role": "",
        "is_external": True,
        "image": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcS5YJzc2mYsowEF1jgaEsUsbhf0fTAO2N0KVPVG8Xc7gVGJU56u_csygBN1&s=10",
    },
    {
        "name": "Deepsok",
        "role": "",
        "is_external": True,
        "image": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRXMTJC9IPOp6XVbJdLuFIEizwSRwbAAcjdy_sXAlI0XegLqYjrKSRqcuQ&s=10",
    },
    {
        "name": "Besdong B",
        "role": "you are the only one",
        "is_external": False,
        "image": "asset/images/about-image/bsd-b.jpg",
    },
]

PROVIDER_PERKS = [
    {
        "icon": "asset/icons/customer.png",
        "alt": "Steady Customers",
        "title": "Get More Local Clients",
        "description": "Reach thousands of customers actively searching for home repair, cleaning, and installation services near them.",
    },
    {
        "icon": "asset/icons/booking.png",
        "alt": "Flexible Schedule",
        "title": "Work On Your Schedule",
        "description": "Choose your working days, service areas, and time slots with full control over every booking you accept.",
    },
    {
        "icon": "asset/icons/Pricing.png",
        "alt": "Set Your Own Rates",
        "title": "Set Your Own Pricing",
        "description": "Create clear service packages and custom quotes that reflect your experience and quality of workmanship.",
    },
    {
        "icon": "asset/icons/verify.png",
        "alt": "Verified Badge",
        "title": "Build Verified Reputation",
        "description": "Stand out with our Verified Professional badge and collect 5-star customer reviews to win repeat business.",
    },
]

ONBOARDING_STEPS = [
    {
        "number": "1",
        "title": "Submit Your Application",
        "description": "Fill out the quick form below with your trade category, service city, and contact details.",
    },
    {
        "number": "2",
        "title": "Quick Profile Verification",
        "description": "Our team reviews your skills and ID within 24–48 hours and activates your Verified badge.",
    },
    {
        "number": "3",
        "title": "Accept Bookings & Grow",
        "description": "Receive customer requests directly, complete great work, and grow your monthly income.",
    },
]

PROVIDER_SPOTLIGHTS = [
    {
        "name": "Sokha Ny",
        "role": "Master Electrician",
        "city": "Phnom Penh",
        "exp": "6 yrs exp.",
        "rating": "4.9",
        "avatar": "asset/images/naruto.jpg",
        "quote": "Since joining ServiceFinder KH, I receive steady weekly bookings without spending money on ads.",
        "jobs": "120+",
    },
    {
        "name": "Vandeth Kem",
        "role": "Plumbing Specialist",
        "city": "Battambang",
        "exp": "5 yrs exp.",
        "rating": "4.8",
        "avatar": "asset/images/kakashi.jpg",
        "quote": "Customers trust the Verified badge right away, and scheduling jobs around my availability is super easy.",
        "jobs": "95+",
    },
    {
        "name": "Srey Pich",
        "role": "Home Cleaning Lead",
        "city": "Phnom Penh",
        "exp": "4 yrs exp.",
        "rating": "4.9",
        "avatar": "asset/images/sasuke.jpg",
        "quote": "Our cleaning team doubled our regular clients in 3 months thanks to verified customer reviews.",
        "jobs": "150+",
    },
]

INCLUDED_ITEMS = [
    "Detailed electrical safety inspection",
    "Wiring, switch, and socket repairs",
    "Circuit breaker & fault diagnosis",
    "Post-repair load & safety testing",
]

SERVICE_PROCESS_STEPS = [
    {"number": "1", "title": "Book & Schedule", "description": "Pick a convenient date and time slot online.", "active": True},
    {"number": "2", "title": "Expert Inspection", "description": "Technician diagnoses the issue and confirms pricing.", "active": False},
    {"number": "3", "title": "Repair & Testing", "description": "Safe repair completed with full post-service testing.", "active": False},
]

PRICING_PACKAGES = [
    {
        "name": "Basic Inspection",
        "price": "$15.00",
        "description": "Includes on-site safety diagnosis and fault identification.",
        "popular": False,
    },
    {
        "name": "Standard Repair",
        "price": "$35.00",
        "description": "Covers socket/switch replacements and fixing minor wiring issues.",
        "popular": True,
    },
    {
        "name": "Advanced Overhaul",
        "price": "$70.00",
        "description": "Complex circuit repairs, breaker panel upgrades, and full rewiring troubleshooting.",
        "popular": False,
    },
]

SERVICE_FAQS = [
    {
        "question": "Are replacement parts included in the price?",
        "answer": "Labor and inspection are included in each package. Any replacement breakers, outlets, or cables are quoted transparently before work begins.",
        "open": True,
    },
    {
        "question": "Do you offer emergency same-day service?",
        "answer": "Yes! Same-day appointments are available across Phnom Penh and nearby districts depending on technician availability.",
        "open": False,
    },
    {
        "question": "Is there a warranty on electrical repairs?",
        "answer": "All completed repairs include a 30-day workmanship guarantee for your peace of mind.",
        "open": False,
    },
]

CUSTOMER_REVIEWS = [
    {
        "name": "Sophy T.",
        "stars": "5.0",
        "avatar": "asset/images/kakashi.jpg",
        "comment": "Arrived right on time, found the short circuit in 15 minutes, and fixed our kitchen outlets cleanly!",
    },
    {
        "name": "Dara R.",
        "stars": "5.0",
        "avatar": "asset/images/sasuke.jpg",
        "comment": "Very professional technician and clear upfront pricing with no surprise charges.",
    },
    {
        "name": "Bopha D.",
        "stars": "4.9",
        "avatar": "asset/images/naruto.jpg",
        "comment": "Replaced our faulty circuit breaker safely and tested every room before leaving. Highly recommended!",
    },
]


def get_contact_faqs():
    categories_url = reverse("categories")
    provider_url = reverse("provider")
    register_url = reverse("register")
    return [
        {
            "question": "How can I book a service?",
            "answer_html": (
                f'Browse our <a href="{categories_url}">service categories</a>, '
                "select your preferred provider, choose an available date and time, "
                "and confirm your booking online."
            ),
        },
        {
            "question": "How do I report a problem?",
            "answer": "You can report an issue directly from your booking dashboard or send us a message using the contact form above.",
        },
        {
            "question": "How can I become a provider?",
            "answer_html": (
                f'Visit <a href="{provider_url}">Become a Provider</a> or click '
                f'<a href="{register_url}">Sign Up</a> at the top right, choose the '
                "Service Provider option, and complete our quick verification process."
            ),
        },
        {
            "question": "How can I contact customer support?",
            "answer": "Reach us via email at support@servicefinder.kh, call +855 23 999 888 during business hours, or fill out the form above.",
        },
    ]
