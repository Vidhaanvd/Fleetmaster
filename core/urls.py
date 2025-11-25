from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('vehicles/', views.vehicle_list, name='vehicle_list'),
    path('drivers/', views.driver_list, name='driver_list'),
]
