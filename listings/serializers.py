# listings/serializers.py
from rest_framework import serializers
from .models import Listing, Booking


class ListingSerializer(serializers.ModelSerializer):
    host = serializers.ReadOnlyField(source='host.email')

    class Meta:
        model = Listing
        fields = ['id', 'title', 'description', 'price_per_night', 'location', 'host', 'created_at']


class BookingSerializer(serializers.ModelSerializer):
    guest = serializers.ReadOnlyField(source='guest.email')
    listing_title = serializers.CharField(source='listing.title', read_only=True)

    class Meta:
        model = Booking
        fields = ['id', 'listing', 'listing_title', 'guest', 'check_in', 'check_out', 'total_price', 'status']
