from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Appointment, Commune, Profile, QuoteRequest, Review, Specialty, Wilaya
from .serializers import (
    AppointmentSerializer,
    CommuneSerializer,
    ProfessionalProfileSerializer,
    QuoteRequestSerializer,
    ReviewSerializer,
    SpecialtySerializer,
    WilayaSerializer,
)


class WilayaListView(generics.ListAPIView):
    queryset = Wilaya.objects.all()
    serializer_class = WilayaSerializer


class CommuneListView(generics.ListAPIView):
    serializer_class = CommuneSerializer

    def get_queryset(self):
        qs = Commune.objects.select_related("wilaya").all()
        wilaya_id = self.request.query_params.get("wilaya")
        if wilaya_id:
            qs = qs.filter(wilaya_id=wilaya_id)
        return qs


class SpecialtyListView(generics.ListAPIView):
    queryset = Specialty.objects.all()
    serializer_class = SpecialtySerializer


class ProfessionalListView(generics.ListAPIView):
    serializer_class = ProfessionalProfileSerializer

    def get_queryset(self):
        qs = (
            Profile.objects.select_related("user", "wilaya", "commune", "specialty")
            .exclude(role=Profile.Role.CLIENT)
            .order_by("-is_verified", "-years_of_experience", "id")
        )
        role = self.request.query_params.get("role")
        wilaya_id = self.request.query_params.get("wilaya")
        commune_id = self.request.query_params.get("commune")
        specialty_id = self.request.query_params.get("specialty")

        if role:
            qs = qs.filter(role=role)
        if wilaya_id:
            qs = qs.filter(wilaya_id=wilaya_id)
        if commune_id:
            qs = qs.filter(commune_id=commune_id)
        if specialty_id:
            qs = qs.filter(specialty_id=specialty_id)
        return qs


class AppointmentListCreateView(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticatedOrReadOnly]
    queryset = Appointment.objects.select_related("client", "professional").all()
    serializer_class = AppointmentSerializer


class QuoteRequestListCreateView(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticatedOrReadOnly]
    serializer_class = QuoteRequestSerializer

    def get_queryset(self):
        qs = QuoteRequest.objects.select_related("client", "professional").all()
        professional_id = self.request.query_params.get("professional")
        client_id = self.request.query_params.get("client")
        if professional_id:
            qs = qs.filter(professional_id=professional_id)
        if client_id:
            qs = qs.filter(client_id=client_id)
        return qs


class ReviewListCreateView(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticatedOrReadOnly]
    serializer_class = ReviewSerializer

    def get_queryset(self):
        qs = Review.objects.select_related("client", "professional").all()
        professional_id = self.request.query_params.get("professional")
        if professional_id:
            qs = qs.filter(professional_id=professional_id)
        return qs


class AppointmentStatusUpdateView(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self, request, pk):
        appointment = Appointment.objects.filter(pk=pk).first()
        if not appointment:
            return Response({"detail": "الموعد غير موجود."}, status=status.HTTP_404_NOT_FOUND)

        new_status = request.data.get("status")
        allowed = {c for c, _ in Appointment.Status.choices}
        if new_status not in allowed:
            return Response({"detail": "حالة الموعد غير صالحة."}, status=status.HTTP_400_BAD_REQUEST)

        appointment.status = new_status
        appointment.save(update_fields=["status"])
        return Response(AppointmentSerializer(appointment).data, status=status.HTTP_200_OK)


class QuoteRespondView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        quote = QuoteRequest.objects.filter(pk=pk).first()
        if not quote:
            return Response({"detail": "طلب عرض السعر غير موجود."}, status=status.HTTP_404_NOT_FOUND)

        quoted_price = request.data.get("quoted_price_dzd")
        provider_response = (request.data.get("provider_response") or "").strip()

        if quoted_price is None:
            return Response(
                {"detail": "يرجى إدخال قيمة العرض (quoted_price_dzd)."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        quote.quoted_price_dzd = quoted_price
        quote.provider_response = provider_response
        quote.status = QuoteRequest.Status.QUOTED
        quote.save(update_fields=["quoted_price_dzd", "provider_response", "status", "updated_at"])
        return Response(QuoteRequestSerializer(quote).data, status=status.HTTP_200_OK)


class QuoteDecisionView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        quote = QuoteRequest.objects.filter(pk=pk).first()
        if not quote:
            return Response({"detail": "طلب عرض السعر غير موجود."}, status=status.HTTP_404_NOT_FOUND)

        decision = request.data.get("decision")
        if decision not in {QuoteRequest.Status.ACCEPTED, QuoteRequest.Status.REJECTED}:
            return Response(
                {"detail": "القرار يجب أن يكون accepted أو rejected."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        quote.status = decision
        quote.save(update_fields=["status", "updated_at"])
        return Response(QuoteRequestSerializer(quote).data, status=status.HTTP_200_OK)
