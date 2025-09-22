from django.urls import path
from .views import AttendeeCreateView, AttendeeListView, AttendeeUpdateView, AttendeeDeleteView
from django.views.generic import TemplateView

urlpatterns = [
    path('', AttendeeCreateView.as_view(), name='register'),
    path('thank-you/', TemplateView.as_view(template_name='EventForm/thank_you.html'), name='thank_you'),
    path('attendees/', AttendeeListView.as_view(), name='attendee_list'),
    path('attendee/<int:pk>/edit/', AttendeeUpdateView.as_view(), name='attendee_edit'),
    path('attendee/<int:pk>/delete/', AttendeeDeleteView.as_view(), name='attendee_confirm_delete'),
]