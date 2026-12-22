import os, sys, django
sys.path.insert(0, "/content/drive/MyDrive/buildora")
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "buildora.settings")
django.setup()

from django.test import Client
client = Client()

print("GET /api/quotes/ ->", client.get("/api/quotes/").status_code)
resp_no_auth = client.post(
    "/api/quotes/",
    data='{"client": 1, "professional": 1, "project_title": "test", "description": "test"}',
    content_type="application/json",
)
print("POST /api/quotes/ without token ->", resp_no_auth.status_code)
