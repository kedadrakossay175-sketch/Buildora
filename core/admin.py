from django.contrib import admin
from .models import (
    Appointment,
    Commune,
    Profile,
    QuoteRequest,
    Review,
    Specialty,
    Wilaya,
)


@admin.register(Wilaya)
class WilayaAdmin(admin.ModelAdmin):
    list_display = ("code", "name_ar", "name_fr")
    search_fields = ("code", "name_ar", "name_fr")


@admin.register(Commune)
class CommuneAdmin(admin.ModelAdmin):
    list_display = ("name_ar", "name_fr", "wilaya")
    list_filter = ("wilaya",)
    search_fields = ("name_ar", "name_fr")


@admin.register(Specialty)
class SpecialtyAdmin(admin.ModelAdmin):
    list_display = ("name_ar", "name_fr")
    search_fields = ("name_ar", "name_fr")


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "role", "wilaya", "commune", "specialty", "is_verified")
    list_filter = ("role", "wilaya", "is_verified")
    search_fields = ("user__username", "user__email", "company_or_office_name", "phone")


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ("client", "professional", "scheduled_at", "status")
    list_filter = ("status",)
    search_fields = ("client__username", "professional__company_or_office_name")


@admin.register(QuoteRequest)
class QuoteRequestAdmin(admin.ModelAdmin):
    list_display = (
        "project_title",
        "client",
        "professional",
        "quoted_price_dzd",
        "status",
        "created_at",
    )
    list_filter = ("status",)
    search_fields = ("project_title", "client__username", "professional__company_or_office_name")


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("professional", "client", "rating", "created_at")
    list_filter = ("rating",)
    search_fields = ("professional__company_or_office_name", "client__username")
