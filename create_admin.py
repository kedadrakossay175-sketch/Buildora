import os, sys, django
sys.path.insert(0, "/content/drive/MyDrive/buildora")
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "buildora.settings")
django.setup()

from django.contrib.auth import get_user_model
User = get_user_model()

username = "admin_buildora"
email = "admin@buildora.dz"
password = "BuildoraAdmin2026!"

if not User.objects.filter(username=username).exists():
    User.objects.create_superuser(username=username, email=email, password=password)
    print(f"تم إنشاء المدير: {username} / كلمة المرور: {password}")
else:
    print(f"حساب المدير {username} موجود مسبقاً")
