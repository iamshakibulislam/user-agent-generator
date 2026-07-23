from django import forms
from django.contrib.auth.forms import UserCreationForm, PasswordChangeForm
from django.contrib.auth import password_validation
from .models import CustomUser, Subscription


class RegistrationForm(UserCreationForm):
    name = forms.CharField(max_length=150)
    email = forms.EmailField()

    class Meta:
        model = CustomUser
        fields = ["name", "email", "password1", "password2"]

    def save(self, commit=True):
        user = super().save(commit=False)
        user.username = self.cleaned_data["email"]
        if commit:
            user.save()
        return user


class SettingsForm(PasswordChangeForm):
    name = forms.CharField(max_length=150, required=False)

    def __init__(self, user, *args, **kwargs):
        super().__init__(user, *args, **kwargs)
        if user and user.name:
            self.fields["name"].initial = user.name
        self.fields["old_password"].label = "Current Password"
        self.fields["old_password"].required = False
        self.fields["new_password1"].label = "New Password"
        self.fields["new_password1"].required = False
        self.fields["new_password2"].label = "Confirm New Password"
        self.fields["new_password2"].required = False

    def clean_new_password1(self):
        pw = self.cleaned_data.get("new_password1")
        if pw:
            password_validation.validate_password(pw, self.user)
        return pw

    def clean_new_password2(self):
        pw1 = self.cleaned_data.get("new_password1")
        pw2 = self.cleaned_data.get("new_password2")
        if pw1 and pw2 and pw1 != pw2:
            raise forms.ValidationError("Passwords don't match.")
        return pw2

    def clean_old_password(self):
        old = self.cleaned_data.get("old_password")
        if old and not self.user.check_password(old):
            raise forms.ValidationError("Current password is incorrect.")
        return old

    def clean(self):
        cleaned_data = self.cleaned_data
        old = cleaned_data.get("old_password")
        new1 = cleaned_data.get("new_password1")
        new2 = cleaned_data.get("new_password2")
        if any([old, new1, new2]):
            if not old:
                self.add_error("old_password", "Required to change password.")
            if not new1:
                self.add_error("new_password1", "Required to change password.")
            if not new2:
                self.add_error("new_password2", "Required to change password.")
        return cleaned_data


class SubscriptionForm(forms.ModelForm):
    class Meta:
        model = Subscription
        fields = ["phone_number", "transaction_id"]
