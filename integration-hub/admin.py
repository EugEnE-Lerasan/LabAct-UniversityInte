from django.contrib import admin
from .models import IntegrationLog

@admin.register(IntegrationLog)
class IntegrationLogAdmin(admin.ModelAdmin):
    list_display = ("student_id", "endpoint", "status", "created_at")
    search_fields = ("student_id", "endpoint", "status")
    list_filter = ("status", "created_at")