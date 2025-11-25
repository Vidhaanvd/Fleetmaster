from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError

class Vendor(models.Model):
    VENDOR_LEVELS = (
        ('SUPER', 'Super Vendor'),
        ('REGIONAL', 'Regional Vendor'),
        ('CITY', 'City Vendor'),
        ('LOCAL', 'Local Vendor'),
    )
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='vendor_profile')
    level = models.CharField(max_length=20, choices=VENDOR_LEVELS)
    parent = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True, related_name='sub_vendors')
    name = models.CharField(max_length=100)
    
    def __str__(self):
        return f"{self.name} ({self.get_level_display()})"

    def clean(self):
        if self.level == 'SUPER' and self.parent is not None:
            raise ValidationError("Super Vendor cannot have a parent.")

class Vehicle(models.Model):
    FUEL_TYPES = (('PETROL', 'Petrol'), ('DIESEL', 'Diesel'), ('EV', 'Electric'), ('CNG', 'CNG'))
    
    vendor = models.ForeignKey(Vendor, on_delete=models.CASCADE, related_name='vehicles')
    registration_number = models.CharField(max_length=20, unique=True)
    model = models.CharField(max_length=50)
    capacity = models.IntegerField()
    fuel_type = models.CharField(max_length=10, choices=FUEL_TYPES)
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return self.registration_number

class Driver(models.Model):
    vendor = models.ForeignKey(Vendor, on_delete=models.CASCADE, related_name='drivers')
    name = models.CharField(max_length=100)
    license_number = models.CharField(max_length=50, unique=True)
    assigned_vehicle = models.OneToOneField(Vehicle, on_delete=models.SET_NULL, null=True, blank=True, related_name='driver')
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return self.name

class Document(models.Model):
    DOC_TYPES = (('DL', 'Driving License'), ('RC', 'Registration Certificate'), ('PERMIT', 'Permit'), ('POLLUTION', 'Pollution Cert'))
    
    driver = models.ForeignKey(Driver, on_delete=models.CASCADE, null=True, blank=True, related_name='documents')
    vehicle = models.ForeignKey(Vehicle, on_delete=models.CASCADE, null=True, blank=True, related_name='documents')
    doc_type = models.CharField(max_length=20, choices=DOC_TYPES)
    file = models.FileField(upload_to='documents/')
    expiry_date = models.DateField()
    is_verified = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.doc_type} - {self.expiry_date}"
