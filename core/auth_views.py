from django.contrib.auth import authenticate, get_user_model
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Commune, Profile, Specialty, Wilaya

User = get_user_model()


class RegisterView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        username = (request.data.get("username") or "").strip()
        email = (request.data.get("email") or "").strip()
        password = request.data.get("password") or ""
        role = request.data.get("role") or Profile.Role.CLIENT
        phone = (request.data.get("phone") or "").strip()
        company_or_office_name = (request.data.get("company_or_office_name") or "").strip()
        wilaya_id = request.data.get("wilaya")
        commune_id = request.data.get("commune")
        specialty_id = request.data.get("specialty")

        if not username or not password:
            return Response(
                {"detail": "اسم المستخدم وكلمة المرور مطلوبان."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        if User.objects.filter(username=username).exists():
            return Response(
                {"detail": "اسم المستخدم مستعمل مسبقاً."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        valid_roles = {choice for choice, _ in Profile.Role.choices}
        if role not in valid_roles:
            return Response(
                {"detail": "نوع الحساب غير صالح."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        user = User.objects.create_user(username=username, email=email, password=password)

        wilaya = Wilaya.objects.filter(id=wilaya_id).first() if wilaya_id else None
        commune = Commune.objects.filter(id=commune_id).first() if commune_id else None
        specialty = Specialty.objects.filter(id=specialty_id).first() if specialty_id else None

        profile = Profile.objects.create(
            user=user,
            role=role,
            phone=phone,
            company_or_office_name=company_or_office_name,
            wilaya=wilaya,
            commune=commune,
            specialty=specialty,
        )

        token, _ = Token.objects.get_or_create(user=user)
        return Response(
            {
                "token": token.key,
                "user_id": user.id,
                "username": user.username,
                "role": profile.role,
                "profile_id": profile.id,
            },
            status=status.HTTP_201_CREATED,
        )


class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        username_or_email = (request.data.get("username") or "").strip()
        password = request.data.get("password") or ""

        if not username_or_email or not password:
            return Response(
                {"detail": "يرجى إدخال اسم المستخدم وكلمة المرور."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        user = authenticate(request, username=username_or_email, password=password)
        if user is None and "@" in username_or_email:
            found = User.objects.filter(email__iexact=username_or_email).first()
            if found:
                user = authenticate(request, username=found.username, password=password)

        if user is None:
            return Response(
                {"detail": "بيانات الدخول غير صحيحة."},
                status=status.HTTP_401_UNAUTHORIZED,
            )

        token, _ = Token.objects.get_or_create(user=user)
        profile = getattr(user, "profile", None)
        return Response(
            {
                "token": token.key,
                "user_id": user.id,
                "username": user.username,
                "role": profile.role if profile else None,
                "profile_id": profile.id if profile else None,
            },
            status=status.HTTP_200_OK,
        )
