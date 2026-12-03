from django.contrib import admin
from django.utils import timezone
from datetime import timedelta
from .models import Appointment


class DateAppointmentFilter(admin.SimpleListFilter):
    title = "Date de rendez-vous"
    parameter_name = "filter"

    def lookups(self, request, model_admin):
        return (
            ('today', 'Today'),
            ('upcoming', 'Upcoming'),
            ('week', 'This Week'),
        )

    def queryset(self, request, queryset):
        today = timezone.localdate()
        if self.value() == 'today':
            return queryset.filter(appointment_date__date=today)
        if self.value() == 'upcoming':
            return queryset.filter(appointment_date__gt=timezone.now())
        if self.value() == 'week':
            start = today - timedelta(days=today.weekday())
            end = start + timedelta(days=6)
            return queryset.filter(appointment_date__date__range=(start, end))
        return queryset


@admin.action(description="Make them confirmed")
def confirmed_appointments(modeladmin, request, queryset):
    queryset.update(status='CONFIRMED')


@admin.register(Appointment)
class AppointmentAdminPers(admin.ModelAdmin):
    actions = [confirmed_appointments]
    list_display = ('reason', 'status', 'appointment_date', 'doctor', 'patient')
    list_filter = ('status', 'appointment_date', DateAppointmentFilter)  # sans guillemets
    list_editable = ('status',)
    search_fields = ('status', 'reason')
    ordering = ('-appointment_date',)
    list_per_page = 2
    fieldsets = (
        ('Description', {'fields': ('reason', 'prescription', 'status')}),
        ('Date + Duration', {'fields': ('appointment_date', 'duration_minutes')}),
        ('Patients / Doctors', {'fields': ('doctor', 'patient')}),
        ('Planification', {'fields': ('created_at', 'updated_at')}),
    )
    readonly_fields = ('created_at', 'updated_at')