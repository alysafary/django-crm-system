from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import UserCreationForm
from django.db.models import Count, Sum, Q
from django.utils import timezone
from datetime import timedelta
from .models import Customer, Lead, Opportunity, Task, Note


def register_view(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("dashboard")
    else:
        form = UserCreationForm()
    return render(request, "registration/register.html", {"form": form})


def login_view(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("dashboard")
    return render(request, "registration/login.html")


@login_required
def dashboard(request):
    user = request.user
    customers_count = Customer.objects.filter(owner=user).count()
    leads_count = Lead.objects.filter(owner=user).count()
    opportunities_count = Opportunity.objects.filter(owner=user).count()
    tasks_pending = Task.objects.filter(owner=user, status="pending").count()

    total_value = (
        Opportunity.objects.filter(owner=user).aggregate(Sum("value"))["value__sum"]
        or 0
    )
    won_value = (
        Opportunity.objects.filter(owner=user, stage="won").aggregate(Sum("value"))[
            "value__sum"
        ]
        or 0
    )

    recent_customers = Customer.objects.filter(owner=user)[:5]
    recent_opportunities = Opportunity.objects.filter(owner=user)[:5]
    upcoming_tasks = Task.objects.filter(
        owner=user, status__in=["pending", "in_progress"]
    ).order_by("due_date")[:5]

    context = {
        "customers_count": customers_count,
        "leads_count": leads_count,
        "opportunities_count": opportunities_count,
        "tasks_pending": tasks_pending,
        "total_value": total_value,
        "won_value": won_value,
        "recent_customers": recent_customers,
        "recent_opportunities": recent_opportunities,
        "upcoming_tasks": upcoming_tasks,
    }
    return render(request, "crm/dashboard.html", context)


@login_required
def customer_list(request):
    customers = Customer.objects.filter(owner=request.user)
    return render(request, "crm/customer_list.html", {"customers": customers})


@login_required
def customer_detail(request, pk):
    customer = get_object_or_404(Customer, pk=pk, owner=request.user)
    opportunities = customer.opportunities.all()
    tasks = customer.tasks.all()
    notes = customer.notes.all()
    return render(
        request,
        "crm/customer_detail.html",
        {
            "customer": customer,
            "opportunities": opportunities,
            "tasks": tasks,
            "notes": notes,
        },
    )


@login_required
def customer_create(request):
    if request.method == "POST":
        customer = Customer.objects.create(
            name=request.POST["name"],
            email=request.POST["email"],
            phone=request.POST.get("phone", ""),
            company=request.POST.get("company", ""),
            owner=request.user,
        )
        return redirect("customer_detail", pk=customer.pk)
    return render(request, "crm/customer_form.html")


@login_required
def lead_list(request):
    leads = Lead.objects.filter(owner=request.user)
    return render(request, "crm/lead_list.html", {"leads": leads})


@login_required
def lead_create(request):
    if request.method == "POST":
        lead = Lead.objects.create(
            name=request.POST["name"],
            email=request.POST["email"],
            phone=request.POST.get("phone", ""),
            company=request.POST.get("company", ""),
            source=request.POST.get("source", ""),
            owner=request.user,
        )
        return redirect("lead_list")
    return render(request, "crm/lead_form.html")


@login_required
def opportunity_list(request):
    opportunities = Opportunity.objects.filter(owner=request.user)
    return render(
        request, "crm/opportunity_list.html", {"opportunities": opportunities}
    )


@login_required
def opportunity_create(request):
    if request.method == "POST":
        customer = get_object_or_404(
            Customer, pk=request.POST["customer"], owner=request.user
        )
        opportunity = Opportunity.objects.create(
            title=request.POST["title"],
            customer=customer,
            value=request.POST["value"],
            stage=request.POST.get("stage", "prospecting"),
            probability=int(request.POST.get("probability", 0)),
            expected_close_date=request.POST.get("expected_close_date") or None,
            owner=request.user,
        )
        return redirect("opportunity_list")
    customers = Customer.objects.filter(owner=request.user)
    return render(request, "crm/opportunity_form.html", {"customers": customers})


@login_required
def task_list(request):
    tasks = Task.objects.filter(owner=request.user)
    return render(request, "crm/task_list.html", {"tasks": tasks})


@login_required
def task_create(request):
    if request.method == "POST":
        customer_id = request.POST.get("customer")
        opportunity_id = request.POST.get("opportunity")
        task = Task.objects.create(
            title=request.POST["title"],
            description=request.POST.get("description", ""),
            due_date=request.POST.get("due_date") or None,
            priority=request.POST.get("priority", "medium"),
            status=request.POST.get("status", "pending"),
            customer=Customer.objects.get(pk=customer_id) if customer_id else None,
            opportunity=Opportunity.objects.get(pk=opportunity_id)
            if opportunity_id
            else None,
            owner=request.user,
        )
        return redirect("task_list")
    customers = Customer.objects.filter(owner=request.user)
    opportunities = Opportunity.objects.filter(owner=request.user)
    return render(
        request,
        "crm/task_form.html",
        {"customers": customers, "opportunities": opportunities},
    )


@login_required
def note_create(request):
    if request.method == "POST":
        customer_id = request.POST.get("customer")
        opportunity_id = request.POST.get("opportunity")
        Note.objects.create(
            content=request.POST["content"],
            customer=Customer.objects.get(pk=customer_id) if customer_id else None,
            opportunity=Opportunity.objects.get(pk=opportunity_id)
            if opportunity_id
            else None,
            owner=request.user,
        )
        if customer_id:
            return redirect("customer_detail", pk=customer_id)
        elif opportunity_id:
            return redirect("opportunity_list")
    customers = Customer.objects.filter(owner=request.user)
    opportunities = Opportunity.objects.filter(owner=request.user)
    return render(
        request,
        "crm/note_form.html",
        {"customers": customers, "opportunities": opportunities},
    )
