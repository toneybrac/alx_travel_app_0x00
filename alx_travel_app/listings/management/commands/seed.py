# listings/management/commands/seed.py
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from listings.models import Listing
from decimal import Decimal
import random

User = get_user_model()

class Command(BaseCommand):
    help = 'Seed the database with sample listings'

    def handle(self, *args, **options):
        self.stdout.write("Seeding data...")

        # Create or get a host user
        host, created = User.objects.get_or_create(
            email='host@example.com',
            defaults={'first_name': 'John', 'last_name': 'Host'}
        )
        if created:
            host.set_password('password123')
            host.save()

        locations = ['Paris', 'Tokyo', 'New York', 'Bali', 'Dubai', 'London', 'Sydney']
        titles = ['Cozy Apartment', 'Luxury Villa', 'Beach House', 'City Loft', 'Mountain Cabin']

        for i in range(10):
            Listing.objects.create(
                title=f"{random.choice(titles)} in {random.choice(locations)}",
                description=f"Beautiful place in {random.choice(locations)}. Perfect for vacation!",
                price_per_night=Decimal(str(round(random.uniform(80, 500), 2))),
                location=random.choice(locations),
                host=host
            )

        self.stdout.write(self.style.SUCCESS('Successfully seeded 10 listings!'))
