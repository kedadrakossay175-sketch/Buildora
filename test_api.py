import os, sys, django
sys.path.insert(0, "/content/drive/MyDrive/buildora")
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "buildora.settings")
django.setup()

from django.test import Client
client = Client()

endpoints = [
    "/api/wilayas/",
    "/api/communes/?wilaya=1",
    "/api/specialties/",
    "/api/professionals/",
    "/api/appointments/",
    "/api/quotes/",
    "/api/reviews/",
]

for ep in endpoints:
    resp = client.get(ep)
    print(f"{ep} -> HTTP {resp.status_code}")
