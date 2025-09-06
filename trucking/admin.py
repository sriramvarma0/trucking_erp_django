from django.contrib import admin
from .models import Truck

class TruckAdmin(admin.ModelAdmin):
    list_display = ('truck_id', 'name', 'company_name', 'registration_number', 'chassis_number', 'status', 'assigned_driver')
    search_fields = ('truck_id', 'name', 'company_name', 'registration_number', 'chassis_number', 'assigned_driver')
    list_filter = ('status', 'company_name')

admin.site.register(Truck, TruckAdmin)
