from django.contrib import admin
from .models import Customer, Lead, Opportunity, Task, Note


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ["name", "email", "company", "owner", "created_at"]
    list_filter = ["created_at", "owner"]
    search_fields = ["name", "email", "company"]


@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = ["name", "email", "status", "source", "owner", "created_at"]
    list_filter = ["status", "created_at", "owner"]
    search_fields = ["name", "email", "company"]


@admin.register(Opportunity)
class OpportunityAdmin(admin.ModelAdmin):
    list_display = ["title", "customer", "value", "stage", "owner", "created_at"]
    list_filter = ["stage", "created_at", "owner"]
    search_fields = ["title", "customer__name"]


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ["title", "status", "priority", "due_date", "owner", "created_at"]
    list_filter = ["status", "priority", "created_at", "owner"]
    search_fields = ["title", "description"]


@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ["id", "customer", "opportunity", "owner", "created_at"]
    list_filter = ["created_at", "owner"]
    search_fields = ["content"]
