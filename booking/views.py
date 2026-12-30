from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect
from django.shortcuts import render
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Booking, Dish, Restaurant, Table


# HOME PAGE


def home(request):
    restaurants = Restaurant.objects.all()
    return render(request, 'booking/home.html', {'restaurants': restaurants})


def menu(request):
    dishes = Dish.objects.all()
    return render(request, 'booking/menu.html', {'dishes': dishes})


def restaurant_detail(request, pk):
    restaurant = get_object_or_404(Restaurant, pk=pk)
    dishes = Dish.objects.filter(restaurant=restaurant)
    tables = Table.objects.filter(restaurant=restaurant)
    return render(request, 'booking/restaurant_detail.html', {
        'restaurant': restaurant,
        'dishes': dishes,
        'tables': tables,
    })


class BookingCreateView(LoginRequiredMixin, CreateView):
    model = Booking
    # Using only fields that actually exist in your model
    fields = ['table', 'booking_date', 'booking_time', 'guest_count']
    template_name = 'booking/booking_form.html'
    success_url = reverse_lazy('my_bookings')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class BookingListView(LoginRequiredMixin, ListView):
    model = Booking
    template_name = 'booking/my_bookings.html'
    context_object_name = 'bookings'

    def get_queryset(self):
        return Booking.objects.filter(user=self.request.user).order_by('-booking_date', '-booking_time')


# User edits a booking

class BookingUpdateView(LoginRequiredMixin, UpdateView):
    model = Booking
    fields = ['booking_date', 'guest_count']
    template_name = 'booking/booking_form.html'
    success_url = reverse_lazy('my_bookings')

    def get_queryset(self):
        return Booking.objects.filter(user=self.request.user)


# User cancels booking

class BookingDeleteView(LoginRequiredMixin, DeleteView):
    model = Booking
    template_name = 'booking/booking_confirm_delete.html'
    success_url = reverse_lazy('my_bookings')

    def get_queryset(self):
        return Booking.objects.filter(user=self.request.user)
        
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})