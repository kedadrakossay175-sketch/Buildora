import json, os, sys, django
sys.path.insert(0, "/content/drive/MyDrive/buildora")
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "buildora.settings")
django.setup()

from django.test import Client
from django.contrib.auth import get_user_model
from core.models import Profile

User = get_user_model()
client_user, _ = User.objects.get_or_create(username="client_setif_1")
if not client_user.password:
    client_user.set_password("ClientPass123!")
    client_user.save()
Profile.objects.get_or_create(user=client_user, defaults={"role": Profile.Role.CLIENT})

eng_profile = Profile.objects.filter(user__username="setif_engineer_1").first()
client = Client()

q_resp = client.post(
    "/api/quotes/",
    data=json.dumps({
        "client": client_user.id,
        "professional": eng_profile.id,
        "project_title": "دراسة هيكل مسكن R+2 بسطيف",
        "description": "مخطط خرسانة مسلحة وحساب الزلازل",
        "budget_estimate_dzd": "250000.00",
    }),
    content_type="application/json",
)
print("Create Quote ->", q_resp.status_code)
quote_id = q_resp.json()["id"]

r_resp = client.post(
    f"/api/quotes/{quote_id}/respond/",
    data=json.dumps({"quoted_price_dzd": "220000.00", "provider_response": "جاهز خلال 3 أسابيع"}),
    content_type="application/json",
)
print("Respond Quote ->", r_resp.status_code, r_resp.json()["status"])

d_resp = client.post(
    f"/api/quotes/{quote_id}/decision/",
    data=json.dumps({"decision": "accepted"}),
    content_type="application/json",
)
print("Accept Quote ->", d_resp.status_code, d_resp.json()["status"])

a_resp = client.post(
    "/api/appointments/",
    data=json.dumps({
        "client": client_user.id,
        "professional": eng_profile.id,
        "scheduled_at": "2026-12-28T10:00:00Z",
        "notes": "معاينة قطعة الأرض",
    }),
    content_type="application/json",
)
print("Create Appointment ->", a_resp.status_code)
appt_id = a_resp.json()["id"]

s_resp = client.patch(
    f"/api/appointments/{appt_id}/status/",
    data=json.dumps({"status": "confirmed"}),
    content_type="application/json",
)
print("Confirm Appointment ->", s_resp.status_code, s_resp.json()["status"])
