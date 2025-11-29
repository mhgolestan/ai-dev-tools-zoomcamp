from django.contrib import admin
from .models import Todo


@admin.register(Todo)
class TodoAdmin(admin.ModelAdmin):
	list_display = ("id", "title", "due_date", "resolved", "created_at")
	list_filter = ("resolved", "due_date")
	search_fields = ("title", "description")
	ordering = ("resolved", "due_date")

# Register your models here.
