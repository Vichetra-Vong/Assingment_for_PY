from decimal import Decimal
from django.core.management.base import BaseCommand
from services.models import Category, Review, Service, ServiceProvider


class Command(BaseCommand):
    help = 'Seed initial ServiceFinder KH categories, providers, services, and reviews.'

    def handle(self, *args, **options):
        categories_data = [
            ('Electrician', 'asset/icons/electrician.png', 'asset/images/categories-image/electrician.jpg', '+45 Providers', True, True, 1),
            ('Plumber', 'asset/icons/plumber.png', 'asset/images/categories-image/plumber.jpg', '+30 Providers', True, True, 2),
            ('Cleaning', 'asset/icons/home-cleaning.png', 'asset/images/categories-image/cleaning.jpg', '+50 Providers', True, True, 3),
            ('Computer Repair', 'asset/icons/computer-repair.png', 'asset/images/categories-image/computer-repair.jpg', '+30 Providers', True, True, 4),
            ('Painting', 'asset/icons/painting.png', 'asset/images/categories-image/painting.jpg', '+20 Providers', True, True, 5),
            ('Carpentry', 'asset/icons/construction.png', 'asset/images/categories-image/carpentry.jpg', '+25 Providers', False, True, 6),
            ('Tree Trimming', 'asset/icons/home-cleaning.png', 'asset/images/categories-image/tree-trimming.jpg', '+25 Providers', False, True, 7),
            ('Roofing', 'asset/icons/construction.png', 'asset/images/categories-image/roofing.webp', '+15 Providers', False, True, 8),
            ('Air Conditioner', 'asset/icons/air-conditioner.png', 'asset/images/categories-image/electrician.jpg', '+28 Providers', True, False, 9),
            ('Construction', 'asset/icons/construction.png', 'asset/images/categories-image/carpentry.jpg', '+18 Providers', True, False, 10),
            ('Appliance Repair', 'asset/icons/appliance.png', 'asset/images/categories-image/computer-repair.jpg', '+22 Providers', True, False, 11),
        ]

        cat_map = {}
        for name, icon, image, count_label, on_home, on_cats, order in categories_data:
            cat, _ = Category.objects.update_or_create(
                name=name,
                defaults={
                    'icon': icon,
                    'image': image,
                    'provider_count_label': count_label,
                    'show_on_home': on_home,
                    'show_on_categories': on_cats,
                    'order': order,
                },
            )
            cat_map[name] = cat

        providers_data = [
            ('Sokha Ny', 'Electrician', 'Phnom Penh', 'Toul Kork & BKK1', Decimal('4.9'), 'asset/images/naruto.jpg', True, Decimal('15.00'), '6+ years', 'Licensed residential and commercial electrician.'),
            ('Vandeth Kem', 'Plumber', 'Battambang', 'Svay Por & City Center', Decimal('4.8'), 'asset/images/kakashi.jpg', True, Decimal('12.00'), '5+ years', 'Experienced plumber for leak detection and pump setup.'),
            ('Srey Pich', 'Cleaning', 'Phnom Penh', 'Sen Sok & Chroy Changvar', Decimal('4.9'), 'asset/images/sasuke.jpg', True, Decimal('20.00'), '4+ years', 'Eco-friendly deep home and office cleaning team.'),
            ('Dara Chan', 'Computer Repair', 'Siem Reap', 'Sala Kamreuk', Decimal('4.7'), 'asset/images/naruto.jpg', False, Decimal('10.00'), '5+ years', 'Certified PC, Mac, and home networking specialist.'),
            ('Rithy Keo', 'Painting', 'Battambang', 'Ratanak District', Decimal('4.8'), 'asset/images/kakashi.jpg', False, Decimal('25.00'), '7+ years', 'Interior and weatherproof exterior wall painting.'),
            ('Bopha Meas', 'Carpentry', 'Kampong Cham', 'Kampong Cham Town', Decimal('4.9'), 'asset/images/sasuke.jpg', False, Decimal('18.00'), '6+ years', 'Custom furniture, doors, and cabinet repair.'),
        ]

        prov_map = {}
        for name, cat_name, city, subloc, rating, avatar, featured, rate, exp, bio in providers_data:
            prov, _ = ServiceProvider.objects.update_or_create(
                name=name,
                defaults={
                    'category': cat_map[cat_name],
                    'category_name': cat_name,
                    'city': city,
                    'sublocation': subloc,
                    'rating': rating,
                    'avatar': avatar,
                    'is_featured': featured,
                    'is_verified': True,
                    'is_approved': True,
                    'starting_rate': rate,
                    'experience': exp,
                    'bio': bio,
                },
            )
            prov_map[name] = prov

        services_data = [
            (
                'Home Electrical Wiring & Repair',
                'Electrician',
                'Sokha Ny',
                'Safe installation, breaker troubleshooting, lighting setup, and emergency electrical repair.',
                Decimal('15.00'),
                Decimal('4.9'),
                48,
                'Phnom Penh',
                'asset/images/categories-image/electrician.jpg',
            ),
            (
                'Pipe Leak & Bathroom Plumbing',
                'Plumber',
                'Vandeth Kem',
                'Fast leak detection, water pump installation, drain cleaning, and bathroom fixture fitting.',
                Decimal('12.00'),
                Decimal('4.8'),
                36,
                'Battambang',
                'asset/images/categories-image/plumber.jpg',
            ),
            (
                'Deep Home & Office Cleaning',
                'Cleaning',
                'Srey Pich',
                'Thorough room sanitization, kitchen and bathroom scrubbing, and move-in/move-out cleaning packages.',
                Decimal('20.00'),
                Decimal('4.9'),
                62,
                'Phnom Penh',
                'asset/images/categories-image/cleaning.jpg',
            ),
            (
                'Laptop & Desktop Troubleshooting',
                'Computer Repair',
                'Dara Chan',
                'Windows/macOS installation, SSD & RAM upgrades, virus removal, and home Wi-Fi setup.',
                Decimal('10.00'),
                Decimal('4.7'),
                29,
                'Siem Reap',
                'asset/images/categories-image/computer-repair.jpg',
            ),
            (
                'Interior & Exterior Wall Painting',
                'Painting',
                'Rithy Keo',
                'Clean surface preparation, waterproof exterior coating, and smooth modern interior finishes.',
                Decimal('25.00'),
                Decimal('4.8'),
                24,
                'Battambang',
                'asset/images/categories-image/painting.jpg',
            ),
            (
                'Door, Cabinet & Furniture Repair',
                'Carpentry',
                'Bopha Meas',
                'Custom shelving, wooden door alignment, cabinet hinge repair, and home woodwork projects.',
                Decimal('18.00'),
                Decimal('4.9'),
                31,
                'Kampong Cham',
                'asset/images/categories-image/carpentry.jpg',
            ),
        ]

        svc_map = {}
        for title, cat_name, prov_name, desc, price, rating, rev_count, city, image in services_data:
            svc, _ = Service.objects.update_or_create(
                title=title,
                defaults={
                    'category': cat_map[cat_name],
                    'provider': prov_map[prov_name],
                    'description': desc,
                    'price': price,
                    'rating': rating,
                    'reviews_count': rev_count,
                    'city': city,
                    'image': image,
                    'is_verified': True,
                },
            )
            svc_map[title] = svc

        first_svc = svc_map['Home Electrical Wiring & Repair']
        reviews_data = [
            ('Sophy T.', 'asset/images/kakashi.jpg', 5, 'Arrived right on time, found the short circuit in 15 minutes, and fixed our kitchen outlets cleanly!'),
            ('Dara R.', 'asset/images/sasuke.jpg', 5, 'Very professional technician and clear upfront pricing with no surprise charges.'),
            ('Bopha D.', 'asset/images/naruto.jpg', 5, 'Replaced our faulty circuit breaker safely and tested every room before leaving. Highly recommended!'),
        ]
        for author, avatar, rating, comment in reviews_data:
            Review.objects.update_or_create(
                service=first_svc,
                author_name=author,
                defaults={
                    'author_avatar': avatar,
                    'rating': rating,
                    'comment': comment,
                },
            )

        self.stdout.write(
            self.style.SUCCESS(
                f'Seeded {Category.objects.count()} categories, '
                f'{ServiceProvider.objects.count()} providers, '
                f'{Service.objects.count()} services, and '
                f'{Review.objects.count()} reviews.'
            )
        )
