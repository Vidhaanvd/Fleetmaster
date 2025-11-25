from django.contrib import admin
from .models import Vendor, Vehicle, Driver, Document

@admin.register(Vendor)
class VendorAdmin(admin.ModelAdmin):
    list_display = ('name', 'level', 'parent', 'user')
    list_filter = ('level',)
    search_fields = ('name', 'user__username')

@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ('registration_number', 'model', 'vendor', 'is_active')
    list_filter = ('fuel_type', 'is_active', 'vendor')
    search_fields = ('registration_number',)

@admin.register(Driver)
class DriverAdmin(admin.ModelAdmin):
    list_display = ('name', 'license_number', 'vendor', 'assigned_vehicle', 'is_active')
    list_filter = ('is_active', 'vendor')
    search_fields = ('name', 'license_number')

@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ('doc_type', 'expiry_date', 'is_verified', 'driver', 'vehicle')
    list_filter = ('doc_type', 'is_verified')
    actions = ['verify_documents']

    def verify_documents(self, request, queryset):
        queryset.update(is_verified=True)
    verify_documents.short_description = "Mark selected documents as verified"
