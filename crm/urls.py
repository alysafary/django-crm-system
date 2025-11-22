from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
from . import api_views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("register/", views.register_view, name="register"),
    path("login/", views.login_view, name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("customers/", views.customer_list, name="customer_list"),
    path("customers/create/", views.customer_create, name="customer_create"),
    path("customers/<int:pk>/", views.customer_detail, name="customer_detail"),
    path("leads/", views.lead_list, name="lead_list"),
    path("leads/create/", views.lead_create, name="lead_create"),
    path("opportunities/", views.opportunity_list, name="opportunity_list"),
    path("opportunities/create/", views.opportunity_create, name="opportunity_create"),
    path("tasks/", views.task_list, name="task_list"),
    path("tasks/create/", views.task_create, name="task_create"),
    path("notes/create/", views.note_create, name="note_create"),
    path(
        "api/customers/",
        api_views.CustomerListCreate.as_view(),
        name="api_customer_list",
    ),
    path(
        "api/customers/<int:pk>/",
        api_views.CustomerDetail.as_view(),
        name="api_customer_detail",
    ),
    path("api/leads/", api_views.LeadListCreate.as_view(), name="api_lead_list"),
    path("api/leads/<int:pk>/", api_views.LeadDetail.as_view(), name="api_lead_detail"),
    path(
        "api/opportunities/",
        api_views.OpportunityListCreate.as_view(),
        name="api_opportunity_list",
    ),
    path(
        "api/opportunities/<int:pk>/",
        api_views.OpportunityDetail.as_view(),
        name="api_opportunity_detail",
    ),
    path("api/tasks/", api_views.TaskListCreate.as_view(), name="api_task_list"),
    path("api/tasks/<int:pk>/", api_views.TaskDetail.as_view(), name="api_task_detail"),
]
