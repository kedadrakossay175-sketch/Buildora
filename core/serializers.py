from rest_framework import serializers
from .models import Commune, Profile, Specialty, Wilaya


class WilayaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Wilaya
        fields = ["id", "code", "name_ar", "name_fr"]


class CommuneSerializer(serializers.ModelSerializer):
    wilaya_code = serializers.CharField(source="wilaya.code", read_only=True)

    class Meta:
        model = Commune
        fields = ["id", "wilaya", "wilaya_code", "name_ar", "name_fr"]


class SpecialtySerializer(serializers.ModelSerializer):
    class Meta:
        model = Specialty
        fields = ["id", "name_ar", "name_fr"]


class ProfessionalProfileSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source="user.username", read_only=True)
    role_label = serializers.CharField(source="get_role_display", read_only=True)
    wilaya_name_ar = serializers.CharField(source="wilaya.name_ar", read_only=True)
    commune_name_ar = serializers.CharField(source="commune.name_ar", read_only=True)
    specialty_name_ar = serializers.CharField(source="specialty.name_ar", read_only=True)

    class Meta:
        model = Profile
        fields = [
            "id",
            "username",
            "role",
            "role_label",
            "company_or_office_name",
            "phone",
            "wilaya",
            "wilaya_name_ar",
            "commune",
            "commune_name_ar",
            "specialty",
            "specialty_name_ar",
            "years_of_experience",
            "bio",
            "is_verified",
        ]


from .models import Appointment, QuoteRequest, Review


class AppointmentSerializer(serializers.ModelSerializer):
    client_username = serializers.CharField(source="client.username", read_only=True)
    professional_name = serializers.CharField(
        source="professional.company_or_office_name", read_only=True
    )

    class Meta:
        model = Appointment
        fields = [
            "id",
            "client",
            "client_username",
            "professional",
            "professional_name",
            "scheduled_at",
            "notes",
            "status",
            "created_at",
        ]
        read_only_fields = ["status", "created_at"]


class QuoteRequestSerializer(serializers.ModelSerializer):
    client_username = serializers.CharField(source="client.username", read_only=True)
    professional_name = serializers.CharField(
        source="professional.company_or_office_name", read_only=True
    )

    class Meta:
        model = QuoteRequest
        fields = [
            "id",
            "client",
            "client_username",
            "professional",
            "professional_name",
            "project_title",
            "description",
            "budget_estimate_dzd",
            "quoted_price_dzd",
            "provider_response",
            "status",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["quoted_price_dzd", "provider_response", "status", "created_at", "updated_at"]


class ReviewSerializer(serializers.ModelSerializer):
    client_username = serializers.CharField(source="client.username", read_only=True)

    class Meta:
        model = Review
        fields = [
            "id",
            "client",
            "client_username",
            "professional",
            "rating",
            "comment",
            "created_at",
        ]
        read_only_fields = ["created_at"]

    def validate_rating(self, value):
        if value < 1 or value > 5:
            raise serializers.ValidationError("التقييم يجب أن يكون بين 1 و 5.")
        return value
