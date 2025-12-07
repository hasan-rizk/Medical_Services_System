from django.contrib import admin
from .models import User , Doctor , Patient , Pharma , Appointment , Order
admin.site.register(User)
admin.site.register(Doctor)
admin.site.register(Patient)
admin.site.register(Pharma)
admin.site.register(Appointment)
admin.site.register(Order)