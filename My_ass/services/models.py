from django.conf import settings
from django.db import models
from django.utils.text import slugify


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True, blank=True)
    icon = models.CharField(
        max_length=255,
        default='asset/icons/electrician.png',
        help_text='Static path to category icon (e.g. asset/icons/electrician.png)',
    )
    image = models.CharField(
        max_length=255,
        default='asset/images/categories-image/electrician.jpg',
        help_text='Static path to category card image',
    )
    provider_count_label = models.CharField(max_length=50, default='+20 Providers')
    show_on_home = models.BooleanField(default=True)
    show_on_categories = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']
        verbose_name_plural = 'Categories'

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class ServiceProvider(models.Model):
    name = models.CharField(max_length=120)
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='providers',
    )
    category_name = models.CharField(max_length=100, blank=True)
    city = models.CharField(max_length=100, default='Phnom Penh')
    sublocation = models.CharField(max_length=150, default='City Center')
    phone = models.CharField(max_length=40, blank=True)
    email = models.EmailField(blank=True)
    experience = models.CharField(max_length=50, blank=True)
    starting_rate = models.DecimalField(max_digits=8, decimal_places=2, default=15.00)
    rating = models.DecimalField(max_digits=3, decimal_places=1, default=4.9)
    avatar = models.CharField(
        max_length=255,
        default='asset/images/naruto.jpg',
        help_text='Static path to provider avatar image',
    )
    bio = models.TextField(blank=True)
    is_verified = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)
    is_approved = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-is_featured', '-rating', 'name']

    @property
    def display_category(self):
        return self.category.name if self.category else (self.category_name or 'General Service')

    def __str__(self):
        return f'{self.name} ({self.display_category})'


class Service(models.Model):
    title = models.CharField(max_length=180)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        related_name='services',
    )
    provider = models.ForeignKey(
        ServiceProvider,
        on_delete=models.CASCADE,
        related_name='services',
    )
    description = models.TextField()
    price = models.DecimalField(max_digits=8, decimal_places=2, default=15.00)
    rating = models.DecimalField(max_digits=3, decimal_places=1, default=4.8)
    reviews_count = models.PositiveIntegerField(default=0)
    city = models.CharField(max_length=100, default='Phnom Penh')
    image = models.CharField(
        max_length=255,
        default='asset/images/categories-image/electrician.jpg',
    )
    is_verified = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-rating', 'price']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return f'{self.title} - ${self.price}'


class Review(models.Model):
    service = models.ForeignKey(
        Service,
        on_delete=models.CASCADE,
        related_name='reviews',
    )
    author_name = models.CharField(max_length=120)
    author_avatar = models.CharField(
        max_length=255,
        default='asset/images/kakashi.jpg',
    )
    rating = models.PositiveSmallIntegerField(default=5)
    date_label = models.CharField(max_length=50, default='Recently')
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.author_name} ({self.rating}/5) on {self.service.title}'


class Booking(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='bookings',
    )
    service = models.ForeignKey(
        Service,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='bookings',
    )
    package_name = models.CharField(max_length=120)
    service_date = models.CharField(max_length=30)
    time_slot = models.CharField(max_length=60)
    customer_name = models.CharField(max_length=120)
    customer_phone = models.CharField(max_length=40)
    city = models.CharField(max_length=100)
    district = models.CharField(max_length=120, blank=True)
    address = models.CharField(max_length=255)
    notes = models.TextField(blank=True)
    payment_method = models.CharField(max_length=60, default='Cash After Service')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'Booking #{self.pk} - {self.customer_name} ({self.package_name})'


class ContactMessage(models.Model):
    full_name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=40, blank=True)
    subject = models.CharField(max_length=120, default='General Inquiry')
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.full_name} - {self.subject}'
