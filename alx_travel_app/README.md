alx_travel_app_0x00

# ALX Travel App - Milestone 2

## Task 0: Database Modeling and Data Seeding

### Models Created:
- Listing (with UUID, price, host)
- Booking (with status, dates, total price)
- Review (with rating 1-5, unique per user/listing)

### Features:
- UUID primary keys
- Proper ForeignKey relationships
- Serializers for Listing and Booking
- Management command `python manage.py seed` to populate sample data

### Run Seeder:
```bash
python manage.py seed
