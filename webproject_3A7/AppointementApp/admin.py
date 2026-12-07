from django.contrib import admin
from .models import Appointement
from AccountApp.models import Doctor
from django.utils import timezone
from datetime import timedelta
# Register your models here.


class DateAppointementFilter(admin.SimpleListFilter):
    title='date du rdv'
    parameter_name='filter'
    def lookups(self, request, model_admin):
        return [('today','Today'),
                ('upcomming','Upcomming App'),
                ('week','This week')]
    def queryset(self, request, queryset):
        today=timezone.localdate()
        if self.value()=='today':
            return queryset.filter(appointment_date=today)
        if self.value()=='upcomming': 
            return  queryset.filter(appointment_date__gt=today)
        if self.value()=='week': 
            start=today- timedelta(days=today.weekday())
            end=start+ timedelta(days=6)
            return queryset.filter(appointment_date__range=(start,end))
        return queryset

@admin.action(description="make them confirmed")
def confirmed_appointement(model,req,queryset):
    queryset.update(status="CONFIRMED")
#@admin.register(Appointement)
class AppointementAdminPers(admin.ModelAdmin):
    actions=[confirmed_appointement]
    list_display =('reason','status','duration_minutes','appointment_date')
    list_filter=('status','appointment_date',DateAppointementFilter)
    list_editable=('status',)
    search_fields= ('status','reason','patient__last_name')
    list_per_page =2
    ordering=('-appointment_date',)
    fieldsets = (
        ('Description', {
            'fields' : ('reason','status','prescription')
        }),
        ('Date + duration', {
            'fields' : ('appointment_date','duration_minutes')
        }),
        ('Patients/Doctors', {
                'fields' : ('patient','doctor')
        }),
         ('Panification', {
                        'fields' : ('created_at','update_at')
                }),
    )
    readonly_fields =('created_at','update_at')
admin.site.register(Appointement,AppointementAdminPers)