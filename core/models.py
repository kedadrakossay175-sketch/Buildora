from django.conf import settings
from django.db import models


class Wilaya(models.Model):
    code = models.CharField(max_length=10, unique=True)
    name_ar = models.CharField(max_length=100)
    name_fr = models.CharField(max_length=100)

    class Meta:
        ordering = ["code"]

    def __str__(self):
        return f"{self.code} - {self.name_ar}"


class Commune(models.Model):
    wilaya = models.ForeignKey(Wilaya, on_delete=models.CASCADE, related_name="communes")
    name_ar = models.CharField(max_length=100)
    name_fr = models.CharField(max_length=100)

    class Meta:
        ordering = ["name_ar"]

    def __str__(self):
        return f"{self.name_ar} ({self.wilaya.name_ar})"


class Specialty(models.Model):
    name_ar = models.CharField(max_length=120, unique=True)
    name_fr = models.CharField(max_length=120, unique=True)

    class Meta:
        ordering = ["name_ar"]

    def __str__(self):
        return self.name_ar


class Profile(models.Model):
    class Role(models.TextChoices):
        CLIENT = "client", "زبون"
        CIVIL_ENGINEER = "civil_engineer", "مهندس مدني"
        ARCHITECT = "architect", "مهندس معماري"
        STUDY_OFFICE = "study_office", "مكتب دراسات"
        LAB = "lab", "مخبر تحاليل"
        CONSTRUCTION_COMPANY = "construction_company", "شركة بناء"

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile",
    )
    role = models.CharField(max_length=30, choices=Role.choices, default=Role.CLIENT)
    phone = models.CharField(max_length=25, blank=True)
    wilaya = models.ForeignKey(
        Wilaya, on_delete=models.SET_NULL, null=True, blank=True, related_name="profiles"
    )
    commune = models.ForeignKey(
        Commune, on_delete=models.SET_NULL, null=True, blank=True, related_name="profiles"
    )
    specialty = models.ForeignKey(
        Specialty, on_delete=models.SET_NULL, null=True, blank=True, related_name="profiles"
    )
    company_or_office_name = models.CharField(max_length=180, blank=True)
    bio = models.TextField(blank=True)
    years_of_experience = models.PositiveIntegerField(default=0)
    is_verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.get_role_display()}"


class Appointment(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "قيد الانتظار"
        CONFIRMED = "confirmed", "مؤكد"
        CANCELLED = "cancelled", "ملغى"
        COMPLETED = "completed", "مكتمل"

    client = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="client_appointments",
    )
    professional = models.ForeignKey(
        Profile,
        on_delete=models.CASCADE,
        related_name="professional_appointments",
    )
    scheduled_at = models.DateTimeField()
    notes = models.TextField(blank=True)
    status = models.CharField(
        max_length=20, choices=Status.choices, default=Status.PENDING
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-scheduled_at"]

    def __str__(self):
        return f"موعد {self.client.username} مع {self.professional}"


class QuoteRequest(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "بانتظار الرد"
        QUOTED = "quoted", "تم إرسال العرض"
        ACCEPTED = "accepted", "مقبول"
        REJECTED = "rejected", "مرفوض"

    client = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="sent_quotes",
    )
    professional = models.ForeignKey(
        Profile,
        on_delete=models.CASCADE,
        related_name="received_quotes",
    )
    project_title = models.CharField(max_length=200)
    description = models.TextField()
    budget_estimate_dzd = models.DecimalField(
        max_digits=12, decimal_places=2, null=True, blank=True
    )
    quoted_price_dzd = models.DecimalField(
        max_digits=12, decimal_places=2, null=True, blank=True
    )
    provider_response = models.TextField(blank=True)
    status = models.CharField(
        max_length=20, choices=Status.choices, default=Status.PENDING
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Devis: {self.project_title} ({self.get_status_display()})"


class Review(models.Model):
    client = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="written_reviews",
    )
    professional = models.ForeignKey(
        Profile,
        on_delete=models.CASCADE,
        related_name="reviews",
    )
    rating = models.PositiveSmallIntegerField()
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["client", "professional"],
                name="unique_client_professional_review",
            )
        ]

    def __str__(self):
        return f"{self.rating}/5 - {self.professional}"
