
from django.contrib import admin
from .models import Dataset


@admin.register(Dataset)
class DatasetAdmin(admin.ModelAdmin):
    list_display = ("id","name","user","created_at",)
    list_filter = ("created_at","user",)
    search_fields = ("name","description","user__username",)
    ordering = ("-created_at",)