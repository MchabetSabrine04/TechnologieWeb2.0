from datetime import timedelta

from django.contrib import admin
from django.utils import timezone

from .models import Appointement


# ---------------------------------------------------------------------------
# Filtre personnalisé : date du rendez-vous
# ---------------------------------------------------------------------------
class DateRangeFilter(admin.SimpleListFilter):
    title = "date du rendez-vous"
    parameter_name = "periode"

    def lookups(self, request, model_admin):
        return (
            ("today", "Today"),
            ("week", "This week"),
            ("upcoming", "Upcoming"),
        )

    def queryset(self, request, queryset):
        today = timezone.localdate()
        if self.value() == "today":
            return queryset.filter(appointment_date=today)
        if self.value() == "week":
            start = today - timedelta(days=today.weekday())   # lundi
            end = start + timedelta(days=6)                   # dimanche
            return queryset.filter(appointment_date__range=(start, end))
        if self.value() == "upcoming":
            return queryset.filter(appointment_date__gt=today)
        return queryset


# ---------------------------------------------------------------------------
# Actions
# ---------------------------------------------------------------------------
@admin.action(description="Confirmer les rendez-vous sélectionnés")
def confirm_appointements(modeladmin, request, queryset):
    queryset.update(status=Appointement.Status.CONFIRMED)


@admin.action(description="Annuler les rendez-vous sélectionnés")
def cancel_appointements(modeladmin, request, queryset):
    queryset.update(status=Appointement.Status.CANCELLED)


# ---------------------------------------------------------------------------
# Inline (importé dans AccountApp/admin.py pour la fiche Patient)
# ---------------------------------------------------------------------------
class AppointementInline(admin.StackedInline):
    model = Appointement
    extra = 0
    fields = ("doctor", "appointment_date", "duration_minutes", "status", "reason")
    show_change_link = True


# ---------------------------------------------------------------------------
# ModelAdmin
# ---------------------------------------------------------------------------
@admin.register(Appointement)
class AppointementAdmin(admin.ModelAdmin):
    actions = [confirm_appointements, cancel_appointements]
    list_display = ("appointment_date", "doctor", "patient",
                    "duration_minutes", "status")
    list_filter = ("status", "doctor", DateRangeFilter)
    search_fields = ("patient__last_name", "patient__national_id",
                     "doctor__last_name", "doctor__licence_number")
    ordering = ("-appointment_date",)
    readonly_fields = ("created_at", "update_at")
    fieldsets = (
        ("Participants", {"fields": ("doctor", "patient")}),
        ("Planification", {"fields": ("appointment_date", "duration_minutes", "status")}),
        ("Dossier", {"fields": ("reason", "prescription")}),
        ("Suivi", {"fields": ("created_at", "update_at")}),
    )