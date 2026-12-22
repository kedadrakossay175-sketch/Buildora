import json, os, sys, django
sys.path.insert(0, "/content/drive/MyDrive/buildora")
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "buildora.settings")
django.setup()

from django.test import Client
from django.contrib.auth import get_user_model
User = get_user_model()
User.objects.filter(username="setif_engineer_1").delete()

client = Client()
reg_resp = client.post(
    "/api/auth/register/",
    data=json.dumps({
        "username": "setif_engineer_1",
        "email": "eng1@buildora.dz",
        "password": "StrongPassword123!",
        "role": "civil_engineer",
        "phone": "0550123456",
        "company_or_office_name": "مكتب السطيف للهندسة المدنية",
        "wilaya": 1,
    }),
    content_type="application/json",
)
print("Register ->", reg_resp.status_code, reg_resp.json())

login_resp = client.post(
    "/api/auth/login/",
    data=json.dumps({
        "username": "setif_engineer_1",
        "password": "StrongPassword123!",
    }),
    content_type="application/json",
)
print("Login ->", login_resp.status_code, login_resp.json())
