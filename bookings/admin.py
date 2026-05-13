from django.contrib import admin
from .models import Booking, Review,Payment

admin.site.register(Booking)
admin.site.register(Review)
admin.site.register(Payment)