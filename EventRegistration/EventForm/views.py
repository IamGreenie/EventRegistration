from django.shortcuts import render
from django.views.generic import ListView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .forms import AttendeeForm
from .models import Attendee


class AttendeeCreateView(CreateView):
    model = Attendee
    form_class = AttendeeForm
    template_name = 'EventForm/register.html'
    success_url = reverse_lazy('thank_you')

class AttendeeListView(ListView):
    model = Attendee
    template_name = 'EventForm/attendee_list.html'
    context_object_name = 'attendees'

class AttendeeUpdateView(UpdateView):
    model = Attendee
    form_class = AttendeeForm
    template_name = 'EventForm/attendee_edit.html'
    success_url = reverse_lazy('attendee_list')

class AttendeeDeleteView(DeleteView):
    model = Attendee
    template_name = 'EventForm/attendee_confirm_delete.html'
    success_url = reverse_lazy('attendee_list')