import json
import json
from datetime import date, datetime, timedelta
from django.shortcuts import render, redirect
from django.contrib.auth import login as auth_login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.utils import timezone
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import update_session_auth_hash
from django.db.models import Sum, Count
from .forms import RegistrationForm, SettingsForm, SubscriptionForm
from .ua_generator import generate_user_agents
from .models import UAGenerationLog, Subscription


def login_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")
        user = authenticate(request, username=email, password=password)
        if user is not None:
            auth_login(request, user)
            return redirect("dashboard")
        messages.error(request, "Invalid email or password.")
    return render(request, "login.html")


def register_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            return redirect("dashboard")
        messages.error(request, "Please correct the errors below.")
    else:
        form = RegistrationForm()
    return render(request, "register.html", {"form": form})


@login_required
def dashboard_view(request):
    raw_date = request.GET.get("date", "")
    if raw_date:
        try:
            selected_date = datetime.strptime(raw_date, "%Y-%m-%d").date()
        except ValueError:
            selected_date = date.today()
    else:
        selected_date = date.today()

    start_dt = datetime(selected_date.year, selected_date.month, selected_date.day)
    end_dt = start_dt + timedelta(days=1)

    logs = UAGenerationLog.objects.filter(
        user=request.user,
        created_at__gte=start_dt,
        created_at__lt=end_dt,
    )

    total_today = logs.aggregate(total=Sum("quantity"))["total"] or 0
    gen_count = logs.count()

    top_os = (
        logs.values("os_used")
        .annotate(cnt=Count("id"))
        .exclude(os_used="")
        .order_by("-cnt")[:5]
    )
    top_browser = (
        logs.values("browser_used")
        .annotate(cnt=Count("id"))
        .exclude(browser_used="")
        .order_by("-cnt")[:5]
    )

    all_time = UAGenerationLog.objects.filter(user=request.user).aggregate(
        total=Sum("quantity")
    )["total"] or 0

    has_sub = request.user.has_active_subscription()
    if has_sub:
        active_sub = request.user.subscriptions.filter(
            status="active", end_date__gt=timezone.now()
        ).first()
        plan_label = active_sub.get_plan_display() if active_sub else "Pro"
    else:
        plan_label = "Free"

    context = {
        "selected_date": selected_date.isoformat(),
        "total_today": total_today,
        "gen_count": gen_count,
        "all_time_total": all_time,
        "subscription_plan": plan_label,
        "top_os": list(top_os),
        "top_browser": list(top_browser),
    }
    return render(request, "dashboard.html", context)


@login_required
def user_agent_view(request):
    if not request.user.has_active_subscription():
        return redirect("billing")
    return render(request, "user_agent.html")


@login_required
def settings_view(request):
    if request.method == "POST":
        form = SettingsForm(request.user, request.POST)
        if form.is_valid():
            name = form.cleaned_data.get("name")
            if name:
                request.user.name = name
                request.user.save(update_fields=["name"])
            new_password = form.cleaned_data.get("new_password1")
            if new_password:
                form.save()
                update_session_auth_hash(request, user=request.user)
            messages.success(request, "Settings updated successfully.")
            return redirect("settings")
        messages.error(request, "Please correct the errors below.")
    else:
        form = SettingsForm(request.user)
    return render(request, "settings.html", {"form": form})


@csrf_exempt
@login_required
def generate_ua_api(request):
    if request.method == "POST":
        if not request.user.has_active_subscription():
            return JsonResponse({"error": "No active subscription.", "redirect": "/billing/"}, status=402)
        data = json.loads(request.body)
        os_type = data.get("os", "Android")
        browser = data.get("browser", "Chrome")
        inapp = data.get("inapp", "None")
        country = data.get("country", "Random")
        quantity = min(int(data.get("quantity", 10)), 500)
        random_all = data.get("random_all", False)
        custom_builds = data.get("custom_builds", "")
        custom_versions = data.get("custom_versions", "")

        os_list = os_type if isinstance(os_type, list) else [os_type]
        browser_list = browser if isinstance(browser, list) else [browser]
        inapp_list = inapp if isinstance(inapp, list) else [inapp]
        country_list = country if isinstance(country, list) else [country]

        builds_list = [b.strip() for b in custom_builds.split("\n") if b.strip()] if custom_builds else None
        versions_list = [v.strip() for v in custom_versions.split("\n") if v.strip()] if custom_versions else None

        results = generate_user_agents(
            os_list, browser_list, inapp_list, country_list, quantity,
            random_all=random_all,
            custom_builds=builds_list,
            custom_versions=versions_list,
        )

        os_label = os_type if isinstance(os_type, str) else ", ".join(os_type)
        browser_label = browser if isinstance(browser, str) else ", ".join(browser)
        UAGenerationLog.objects.create(
            user=request.user,
            quantity=quantity,
            os_used=os_label,
            browser_used=browser_label,
        )

        return JsonResponse({"user_agents": results})
    return JsonResponse({"error": "POST required"}, status=400)


@login_required
def billing_view(request):
    pending_sub = request.user.subscriptions.filter(status="pending").first()
    active_sub = request.user.subscriptions.filter(
        status="active", end_date__gt=timezone.now()
    ).first()

    plan_prices = {
        "monthly": 500,
        "6months": 2500,
        "12months": 3000,
    }

    context = {
        "active_sub": active_sub,
        "pending_sub": pending_sub,
        "plan_prices": plan_prices,
    }
    return render(request, "billing.html", context)


@csrf_exempt
@login_required
def subscribe_api(request):
    if request.method != "POST":
        return JsonResponse({"error": "POST required"}, status=400)

    data = json.loads(request.body)
    plan = data.get("plan")
    phone_number = data.get("phone_number", "").strip()
    transaction_id = data.get("transaction_id", "").strip()

    if plan not in ("monthly", "6months", "12months"):
        return JsonResponse({"error": "Invalid plan."}, status=400)
    if not phone_number:
        return JsonResponse({"error": "Phone number is required."}, status=400)
    if not transaction_id:
        return JsonResponse({"error": "Transaction ID is required."}, status=400)

    existing_pending = request.user.subscriptions.filter(status="pending").exists()
    if existing_pending:
        return JsonResponse({"error": "You already have a pending subscription. Please wait for approval."}, status=400)

    amount = {"monthly": 500, "6months": 2500, "12months": 3000}[plan]

    Subscription.objects.create(
        user=request.user,
        plan=plan,
        amount=amount,
        phone_number=phone_number,
        transaction_id=transaction_id,
    )

    return JsonResponse({"success": True})
