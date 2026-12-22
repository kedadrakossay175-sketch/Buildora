import os
import sys
import django

BASE_DIR = "/content/drive/MyDrive/buildora"
sys.path.insert(0, BASE_DIR)
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "buildora.settings")
django.setup()

from core.models import Commune, Specialty, Wilaya

setif, _ = Wilaya.objects.get_or_create(
    code="19",
    defaults={"name_ar": "سطيف", "name_fr": "Sétif"},
)

communes = [
    ("سطيف", "Sétif"),
    ("العلمة", "El Eulma"),
    ("عين ولمان", "Aïn Oulmène"),
    ("بوقاعة", "Bougaâ"),
    ("عين أرنات", "Aïn Arnat"),
    ("بني عزيز", "Béni Aziz"),
    ("صالح باي", "Salah Bey"),
    ("قجال", "Guidjel"),
    ("بئر العرش", "Bir El Arch"),
    ("عموشة", "Amoucha"),
]

for name_ar, name_fr in communes:
    Commune.objects.get_or_create(
        wilaya=setif,
        name_ar=name_ar,
        defaults={"name_fr": name_fr},
    )

specialties = [
    ("هندسة مدنية", "Génie civil"),
    ("هندسة معمارية", "Architecture"),
    ("دراسات تقنية وخرسانة", "Études techniques & structures"),
    ("مخبر تحاليل التربة والمواد", "Laboratoire sols & matériaux"),
    ("مقاولة وبناء عام", "Entreprise de construction"),
    ("طوبوغرافيا ومسح الأراضي", "Topographie"),
]

for name_ar, name_fr in specialties:
    Specialty.objects.get_or_create(
        name_ar=name_ar,
        defaults={"name_fr": name_fr},
    )

print("الولايات:", Wilaya.objects.count())
print("بلديات سطيف:", Commune.objects.filter(wilaya=setif).count())
print("التخصصات:", Specialty.objects.count())
