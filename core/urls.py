from django.urls import path
from .auth_views import LoginView, RegisterView
from .views import (
    AppointmentListCreateView,
    AppointmentStatusUpdateView,
    CommuneListView,
    ProfessionalListView,
    QuoteDecisionView,
    QuoteRequestListCreateView,
    QuoteRespondView,
    ReviewListCreateView,
    SpecialtyListView,
    WilayaListView,
)

urlpatterns = [
    path("auth/register/", RegisterView.as_view(), name="api-register"),
    path("auth/login/", LoginView.as_view(), name="api-login"),
    path("wilayas/", WilayaListView.as_view(), name="api-wilayas"),
    path("communes/", CommuneListView.as_view(), name="api-communes"),
    path("specialties/", SpecialtyListView.as_view(), name="api-specialties"),
    path("professionals/", ProfessionalListView.as_view(), name="api-professionals"),
    path("appointments/", AppointmentListCreateView.as_view(), name="api-appointments"),
    path("appointments/<int:pk>/status/", AppointmentStatusUpdateView.as_view(), name="api-appointment-status"),
    path("quotes/", QuoteRequestListCreateView.as_view(), name="api-quotes"),
    path("quotes/<int:pk>/respond/", QuoteRespondView.as_view(), name="api-quote-respond"),
    path("quotes/<int:pk>/decision/", QuoteDecisionView.as_view(), name="api-quote-decision"),
    path("reviews/", ReviewListCreateView.as_view(), name="api-reviews"),
]
