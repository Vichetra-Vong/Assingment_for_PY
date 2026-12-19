from django.contrib.auth.models import User
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from .models import (
    Booking,
    Category,
    ContactMessage,
    Service,
    ServiceProvider,
)


class ServiceFinderTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_data')

    def test_all_pages_render_ok(self):
        first_service = Service.objects.first()
        urls = [
            reverse('index'),
            reverse('about'),
            reverse('contact'),
            reverse('categories'),
            reverse('services'),
            reverse('search'),
            reverse('service_detail'),
            reverse('service_detail_slug', kwargs={'slug': first_service.slug}),
            reverse('booking'),
            reverse('provider'),
            reverse('login'),
            reverse('register'),
            reverse('error'),
        ]
        for url in urls:
            resp = self.client.get(url)
            self.assertEqual(resp.status_code, 200, f'Failed on {url}')

    def test_seeded_data_renders_on_home_and_search(self):
        home = self.client.get(reverse('index'))
        self.assertContains(home, 'Sokha Ny')
        self.assertContains(home, 'Toul Kork')
        self.assertContains(home, 'Electrician')

        search = self.client.get(reverse('search'))
        self.assertContains(search, 'Home Electrical Wiring &amp; Repair')
        self.assertEqual(Service.objects.count(), 6)
        self.assertEqual(Category.objects.count(), 11)

    def test_register_login_and_logout_flow(self):
        reg_resp = self.client.post(
            reverse('register'),
            {
                'fullname': 'Dara Test',
                'phone': '012345678',
                'email': 'dara@example.com',
                'password': 'password123',
                'confirm_password': 'password123',
            },
            follow=True,
        )
        self.assertEqual(reg_resp.status_code, 200)
        self.assertTrue(User.objects.filter(email='dara@example.com').exists())

        login_resp = self.client.post(
            reverse('login'),
            {'username': 'dara@example.com', 'password': 'password123'},
            follow=True,
        )
        self.assertEqual(login_resp.status_code, 200)
        self.assertContains(login_resp, 'Dara')
        self.assertContains(login_resp, 'Logout')

        logout_resp = self.client.get(reverse('logout'), follow=True)
        self.assertEqual(logout_resp.status_code, 200)
        self.assertContains(logout_resp, 'Sign Up')

    def test_booking_post_persists_to_database(self):
        resp = self.client.post(
            reverse('booking'),
            {
                'package': 'standard',
                'date': '2026-12-25',
                'time': '09:00 AM',
                'customer_name': 'Sophy Test',
                'customer_phone': '012999888',
                'city': 'Phnom Penh',
                'district': 'BKK1',
                'address': 'Street 63, House 12',
                'notes': 'Check kitchen outlet',
                'payment_method': 'ABA KHQR',
            },
            follow=True,
        )
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(Booking.objects.count(), 1)
        self.assertContains(resp, 'confirmed for Sophy Test')

    def test_contact_post_persists_to_database(self):
        resp = self.client.post(
            reverse('contact'),
            {
                'full_name': 'Vannak Test',
                'email': 'vannak@example.com',
                'phone': '098765432',
                'subject': 'Customer Support',
                'message': 'Hello, I need assistance with my booking.',
            },
            follow=True,
        )
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(ContactMessage.objects.count(), 1)
        self.assertContains(resp, 'Thank you, Vannak Test')

    def test_provider_application_persists_to_database(self):
        before = ServiceProvider.objects.count()
        resp = self.client.post(
            reverse('provider'),
            {
                'full_name': 'Kosal Electrician',
                'phone': '011223344',
                'email': 'kosal@example.com',
                'city': 'Siem Reap',
                'category': 'Electrician',
                'experience': '3-5 years',
                'starting_rate': '20',
                'bio': 'Experienced local electrician.',
            },
            follow=True,
        )
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(ServiceProvider.objects.count(), before + 1)
        created = ServiceProvider.objects.get(name='Kosal Electrician')
        self.assertFalse(created.is_approved)

    def test_custom_404_view_returns_404_status(self):
        from .views import custom_404
        from django.test import RequestFactory

        req = RequestFactory().get('/does-not-exist/')
        resp = custom_404(req)
        self.assertEqual(resp.status_code, 404)
