from django.urls import path
from django.contrib.auth.views import LogoutView
from . import views

urlpatterns = [
    path("", views.login_view, name="login"),
    path("register/", views.register_view, name="register"),
    path("dashboard/", views.dashboard_view, name="dashboard"),
    path("user-agent/", views.user_agent_view, name="user_agent"),
    path("settings/", views.settings_view, name="settings"),
    path("billing/", views.billing_view, name="billing"),
    path("api/generate-ua/", views.generate_ua_api, name="generate_ua_api"),
    path("api/subscribe/", views.subscribe_api, name="subscribe_api"),
    path("logout/", LogoutView.as_view(), name="logout"),
]
