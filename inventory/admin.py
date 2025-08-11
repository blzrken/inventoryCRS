from django.contrib import admin
from .models import InventoryItem

@admin.register(InventoryItem)
class InventoryItemAdmin(admin.ModelAdmin):
    list_display = ['year_awarded', 'project_name', 'project_owner', 'status', 'service']
    list_filter = ['status', 'year_awarded', 'service']
    search_fields = ['project_name', 'project_owner', 'end_user']
    list_per_page = 25
