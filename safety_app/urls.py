from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('contacts/', views.contact_list, name='contact_list'),
    path('contacts/add/', views.add_contact, name='add_contact'),
    path('contacts/edit/<int:pk>/', views.edit_contact, name='edit_contact'),
    path('contacts/delete/<int:pk>/', views.delete_contact, name='delete_contact'),
    path('sos/', views.sos, name='sos'),
    path('trigger_sos/', views.trigger_sos, name='trigger_sos'),
    path('map/', views.live_map, name='live_map'),
    path('history/', views.alert_history, name='alert_history'),
]
