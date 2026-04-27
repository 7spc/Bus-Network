"""Populate the database with sample stations and routes.
Idempotent: uses get_or_create so it can be re-run safely.
"""

from routes.models import Station, Route
from django.contrib.auth import get_user_model

User = get_user_model()

stations_data = [
    ("Cambridge Central", "Cambridge"),
    ("Boston South", "Boston"),
    ("New York Penn", "New York"),
    ("Burlington Depot", "Burlington"),
]

stations = {}
for name, city in stations_data:
    st, _ = Station.objects.get_or_create(name=name, city=city)
    stations[name] = st

routes_data = [
    ("Cambridge Central", "Boston South", 25),
    ("Boston South", "New York Penn", 240),
    ("Cambridge Central", "New York Penn", 250),
    ("Burlington Depot", "Cambridge Central", 45),
]

for origin_name, dest_name, duration in routes_data:
    origin = stations[origin_name]
    dest = stations[dest_name]
    r, _ = Route.objects.get_or_create(origin=origin, destination=dest, duration=duration)

# Add the admin user as a passenger on the first route if present
admin = User.objects.filter(username='admin').first()
if admin:
    first_route = Route.objects.first()
    if first_route:
        first_route.passengers.add(admin)

print('Sample stations and routes created (or already present).')
