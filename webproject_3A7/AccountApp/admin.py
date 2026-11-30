from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from AppointementApp.admin import AppointementInline
from AppointementApp.models import Appointement

from .models import Doctor, Patient, Speciality, User


# User
@admin.register(User)
class UserAdminPero(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Informations personnelles", {
            "fields": ("first_name", "last_name", "email"),
        }),
    )


# Speciality
@admin.register(Speciality)
class SpecialityAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)
    ordering = ("name",)


# Doctor
class AppointementStacked(admin.TabularInline):
    model = Appointement
    extra = 1


@admin.register(Doctor)
class DoctorPersoClass(admin.ModelAdmin):
    inlines = [AppointementStacked]

    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)
        return super().save_model(request, obj, form, change)


# Patient
@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    inlines = [AppointementInline]
    list_display = ("last_name", "first_name", "national_id", "phone", "birth_date")
    search_fields = ("last_name", "first_name", "national_id")
    ordering = ("last_name",)
    fieldsets = (
        ("Compte", {
            "fields": ("username", "password", "first_name", "last_name", "email"),
        }),
        ("Patient", {
            "fields": ("national_id", "phone", "birth_date"),
        }),
    )

    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)
        return super().save_model(request, obj, form, change)