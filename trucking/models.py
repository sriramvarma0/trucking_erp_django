from django.db import models

class Truck(models.Model):
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('inactive', 'Inactive'),
        ('maintenance', 'Maintenance'),
    ]

    truck_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    company_name = models.CharField(max_length=100)
    registration_number = models.CharField(max_length=50, unique=True)
    chassis_number = models.CharField(max_length=50)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    assigned_driver = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.name
