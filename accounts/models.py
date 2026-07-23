from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils import timezone


class CustomUser(AbstractUser):
    name = models.CharField(max_length=150)
    email = models.EmailField(unique=True)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["name", "username"]

    def __str__(self):
        return self.email

    def has_active_subscription(self):
        return self.subscriptions.filter(
            status="active",
            end_date__gt=timezone.now(),
        ).exists()


class Subscription(models.Model):
    PLAN_CHOICES = [
        ("monthly", "Monthly - 500 Taka"),
        ("6months", "6 Months - 2,500 Taka"),
        ("12months", "12 Months - 3,000 Taka"),
    ]
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("active", "Active"),
        ("expired", "Expired"),
    ]

    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name="subscriptions")
    plan = models.CharField(max_length=20, choices=PLAN_CHOICES)
    amount = models.PositiveIntegerField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="pending")
    phone_number = models.CharField(max_length=20)
    transaction_id = models.CharField(max_length=100)
    start_date = models.DateTimeField(null=True, blank=True)
    end_date = models.DateTimeField(null=True, blank=True)
    approved_by = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True, blank=True, related_name="approved_subs")
    approved_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.user.email} — {self.get_plan_display()} [{self.get_status_display()}]"


class UAGenerationLog(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name="generation_logs")
    quantity = models.PositiveIntegerField(default=1)
    os_used = models.CharField(max_length=100, blank=True)
    browser_used = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.user.email} — {self.quantity} UAs @ {self.created_at:%Y-%m-%d %H:%M}"
