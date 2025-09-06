from django import forms
from .models import Truck

class TruckForm(forms.ModelForm):
    class Meta:
        model = Truck
        fields = ['truck_id', 'name', 'company_name', 'registration_number', 'chassis_number', 'status', 'assigned_driver']
        widgets = {
            'status': forms.Select(choices=Truck.STATUS_CHOICES),
        }
