from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Entry


@admin.register(Entry)
class EntryAdmin(admin.ModelAdmin):
    list_display = ("title", "amount", "category", "created_at")
    list_filter = ("category",)