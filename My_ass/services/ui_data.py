"""Static UI lists passed alongside database QuerySets to template components."""

from django.urls import reverse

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

ABOUT_FEATURES = [
    {"css_class": "location", "icon": "asset/icons/location.png", "alt": "Service Centers", "title": "Local Service Centers"},
    {"css_class": "communication", "icon": "asset/icons/communication.png", "alt": "Direct Communication", "title": "Direct Communication"},
    {"css_class": "mission-card", "icon": "asset/icons/mission-card.png", "alt": "Mission and Vision", "title_html": "Mission &amp; <br /> Vision"},
    {"css_class": "verify", "icon": "asset/icons/verify.png", "alt": "Verified Professionals", "title": "Verified Professionals"},
    {"css_class": "customer", "icon": "asset/icons/customer.png", "alt": "Customer Reviews", "title": "Customer Reviews"},
    {"css_class": "booking", "icon": "asset/icons/booking.png", "alt": "Easy Booking", "title": "Easy Booking"},
]

ABOUT_STATS = [
    {"number": "500+", "label": "Verified Providers"},
    {"number": "10,000+", "label": "Happy Customers"},
    {"number": "50+", "label": "Service Categories"},
    {"number": "15,000+", "label": "Completed Bookings"},
]

TEAM_MEMBERS = [
    {"name": "Sok Samnang", "role": "Founder & CEO", "image": "asset/images/naruto.jpg"},
    {"name": "Chan Socheata", "role": "Head of Operations", "image": "asset/images/kakashi.jpg"},
    {"name": "Keo Sarath", "role": "Lead Engineer", "image": "asset/images/sasuke.jpg"},
    {"name": "Vannak Devi", "role": "Community Manager", "image": "asset/images/about-image/bsd-b.jpg"},
]

PROVIDER_BENEFITS = [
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

PROVIDER_STEPS = [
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

PROVIDER_STORIES = [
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

PRICING_PLANS = [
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
