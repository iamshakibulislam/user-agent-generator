from datetime import timedelta
from django.contrib import admin
from django.utils import timezone
from .models import CustomUser, Subscription, UAGenerationLog


@admin.register(Subscription)
class SubscriptionAdmin(admin.ModelAdmin):
    list_display = ["user", "plan", "amount", "status", "transaction_id", "start_date", "end_date", "created_at"]
    list_filter = ["status", "plan"]
    search_fields = ["user__email", "transaction_id", "phone_number"]
    readonly_fields = ["created_at"]

    def approve_subscriptions(self, request, queryset):
        now = timezone.now()
        plan_deltas = {
            "monthly": timedelta(days=30),
            "6months": timedelta(days=183),
            "12months": timedelta(days=365),
        }
        for sub in queryset:
            sub.status = "active"
            sub.start_date = now
            sub.end_date = now + plan_deltas.get(sub.plan, timedelta(days=30))
            sub.approved_by = request.user
            sub.approved_at = now
            sub.save()
        self.message_user(request, f"{queryset.count()} subscription(s) approved.")
    approve_subscriptions.short_description = "Approve selected subscriptions"

    def expire_subscriptions(self, request, queryset):
        queryset.update(status="expired")
        self.message_user(request, f"{queryset.count()} subscription(s) marked as expired.")
    expire_subscriptions.short_description = "Mark selected as expired"

    actions = [approve_subscriptions, expire_subscriptions]


@admin.register(UAGenerationLog)
class UAGenerationLogAdmin(admin.ModelAdmin):
    list_display = ["user", "quantity", "os_used", "browser_used", "created_at"]
    list_filter = ["os_used", "browser_used"]
    search_fields = ["user__email"]
