from rest_framework import serializers
from .models import Customer, Lead, Opportunity, Task


class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = [
            "id",
            "name",
            "email",
            "phone",
            "company",
            "created_at",
            "updated_at",
            "owner",
        ]
        read_only_fields = ["owner", "created_at", "updated_at"]


class LeadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lead
        fields = [
            "id",
            "name",
            "email",
            "phone",
            "company",
            "status",
            "source",
            "created_at",
            "updated_at",
            "owner",
        ]
        read_only_fields = ["owner", "created_at", "updated_at"]


class OpportunitySerializer(serializers.ModelSerializer):
    customer_name = serializers.CharField(source="customer.name", read_only=True)

    class Meta:
        model = Opportunity
        fields = [
            "id",
            "title",
            "customer",
            "customer_name",
            "value",
            "stage",
            "probability",
            "expected_close_date",
            "created_at",
            "updated_at",
            "owner",
        ]
        read_only_fields = ["owner", "created_at", "updated_at"]


class TaskSerializer(serializers.ModelSerializer):
    customer_name = serializers.CharField(source="customer.name", read_only=True)
    opportunity_title = serializers.CharField(
        source="opportunity.title", read_only=True
    )

    class Meta:
        model = Task
        fields = [
            "id",
            "title",
            "description",
            "due_date",
            "priority",
            "status",
            "customer",
            "customer_name",
            "opportunity",
            "opportunity_title",
            "created_at",
            "updated_at",
            "owner",
        ]
        read_only_fields = ["owner", "created_at", "updated_at"]
