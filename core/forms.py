from django import forms
from django.contrib.auth.models import User
from .models import CustomerProfile, CookProfile, DailyMenu, Poll, PollOption

class CookSignUpForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    description = forms.CharField(widget=forms.Textarea(attrs={'rows': 3}), required=False, initial="Delicious home-cooked meals.")
    monthly_subscription_price = forms.DecimalField(max_digits=8, decimal_places=2, initial=1500.00)

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password']

class CustomerSignUpForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password']

class DailyMenuForm(forms.ModelForm):
    class Meta:
        model = DailyMenu
        fields = ['date', 'meal_type', 'items', 'is_holiday']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
        }

class PollForm(forms.ModelForm):
    option1 = forms.CharField(max_length=100, required=True)
    option2 = forms.CharField(max_length=100, required=True)
    option3 = forms.CharField(max_length=100, required=False)
    option4 = forms.CharField(max_length=100, required=False)

    class Meta:
        model = Poll
        fields = ['question']

class AddBalanceForm(forms.Form):
    amount = forms.DecimalField(max_digits=10, decimal_places=2, min_value=1)
    description = forms.CharField(max_length=255, initial="Added to wallet")
