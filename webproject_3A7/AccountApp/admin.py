from django.contrib import admin
from .models import *
from AppointementApp.models import Appointement
from django.contrib.auth.admin import UserAdmin
# Register your models here.
#admin.site.register(User)
@admin.register(User)
class UserAdminPero(UserAdmin):
    add_fieldsets= UserAdmin.add_fieldsets + (
        ('Informations',
          {'fields':('email','first_name','last_name')}
          ),
    )

#class AppointementStacked(admin.StackedInline):
class AppointementStacked(admin.TabularInline):
    model=Appointement
    extra=1
class DoctorPersoClass(admin.ModelAdmin):
    list_display= ('last_name', 'first_name', 'licence_number' , 'phone')
    list_filter = ('specialities',)
    search_fields = ('license_number', 'last_name', 'first_name') 
    ordering = ('last_name',)
    inlines= [AppointementStacked,]
    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)
        return super().save_model(request, obj,
                                   form, change)
admin.site.register(Doctor,DoctorPersoClass)
@admin.register(Patient)
class PersoPatientAdmin(admin.ModelAdmin):
    list_display= ('last_name', 'first_name' , 'phone','birth_date')
    search_fields = ('last_name', 'first_name', 'national_id') 
    ordering = ('last_name',)
    inlines= [AppointementStacked,]
class SpecialityPeroAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',) 
    ordering = ('name',)

admin.site.register(Speciality,SpecialityPeroAdmin)