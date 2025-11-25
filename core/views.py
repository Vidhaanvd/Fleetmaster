from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from .models import Vehicle, Driver, Document

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'core/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def dashboard(request):
    try:
        vendor = request.user.vendor_profile
        total_vehicles = Vehicle.objects.filter(vendor=vendor).count()
        active_drivers = Driver.objects.filter(vendor=vendor, is_active=True).count()
        pending_docs = Document.objects.filter(driver__vendor=vendor, is_verified=False).count()
    except AttributeError:
        # Handle case where user has no vendor profile (e.g. superuser created via CLI)
        total_vehicles = Vehicle.objects.count()
        active_drivers = Driver.objects.filter(is_active=True).count()
        pending_docs = Document.objects.filter(is_verified=False).count()
    
    return render(request, 'core/dashboard.html', {
        'total_vehicles': total_vehicles,
        'active_drivers': active_drivers,
        'pending_docs': pending_docs
    })

@login_required
def vehicle_list(request):
    try:
        vehicles = Vehicle.objects.filter(vendor=request.user.vendor_profile)
    except AttributeError:
        vehicles = Vehicle.objects.all()
    return render(request, 'core/vehicle_list.html', {'vehicles': vehicles})

@login_required
def driver_list(request):
    try:
        drivers = Driver.objects.filter(vendor=request.user.vendor_profile)
    except AttributeError:
        drivers = Driver.objects.all()
    return render(request, 'core/driver_list.html', {'drivers': drivers})
