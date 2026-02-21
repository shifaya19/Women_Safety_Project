from django.contrib import admin
from .models import EmergencyContact, Alert

@admin.register(EmergencyContact)
class EmergencyContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone_number', 'relation', 'user')
    search_fields = ('name', 'phone_number', 'user__username')
    list_filter = ('relation',)

@admin.register(Alert)
class AlertAdmin(admin.ModelAdmin):
    list_display = ('user', 'latitude', 'longitude', 'timestamp', 'status')
    list_filter = ('status', 'timestamp')
    search_fields = ('user__username',)
