from django.contrib import admin
from .models import Table, Booking, Dish, Restaurant

admin.site.register(Table)
admin.site.register(Booking)
admin.site.register(Dish)
admin.site.register(Restaurant)