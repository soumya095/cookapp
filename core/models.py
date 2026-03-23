from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from decimal import Decimal

class CookProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='cook_profile')
    description = models.TextField(blank=True, default="Delicious home-cooked meals.")
    rating = models.DecimalField(max_digits=3, decimal_places=1, default=Decimal('5.0'))
    monthly_subscription_price = models.DecimalField(max_digits=8, decimal_places=2, default=Decimal('1500.00'))
    
    def __str__(self):
        return self.user.username

class CustomerProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='customer_profile')
    balance = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'))
    is_active = models.BooleanField(default=True)
    subscription_paused_until = models.DateField(null=True, blank=True)
    current_cook = models.ForeignKey(CookProfile, on_delete=models.SET_NULL, null=True, blank=True, related_name='customers')
    per_meal_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)

    def __str__(self):
        return f"{self.user.username} - Balance: {self.balance}"

    def is_paused(self):
        if self.subscription_paused_until and self.subscription_paused_until >= timezone.now().date():
            return True
        return False

class SubscriptionRequest(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    ]
    customer = models.ForeignKey(CustomerProfile, on_delete=models.CASCADE, related_name='subscription_requests')
    cook = models.ForeignKey(CookProfile, on_delete=models.CASCADE, related_name='received_requests')
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='Pending')
    date_requested = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('customer', 'cook')

    def __str__(self):
        return f"{self.customer.user.username} -> {self.cook.user.username} ({self.status})"

class DailyMenu(models.Model):
    MEAL_CHOICES = [('Lunch', 'Lunch'), ('Dinner', 'Dinner'), ('Both', 'Both')]
    cook = models.ForeignKey(CookProfile, on_delete=models.CASCADE, related_name='menus')
    date = models.DateField(default=timezone.now)
    meal_type = models.CharField(max_length=10, choices=MEAL_CHOICES, default='Both')
    items = models.TextField(blank=True, help_text="e.g. Rice, Dal, Paneer, Roti")
    is_holiday = models.BooleanField(default=False)

    class Meta:
        unique_together = ('cook', 'date')

    def __str__(self):
        return f"Menu for {self.date} by {self.cook.user.username}"

class Order(models.Model):
    STATUS_CHOICES = [('Pending', 'Pending'), ('Delivered', 'Delivered'), ('Skipped', 'Skipped')]
    customer = models.ForeignKey(CustomerProfile, on_delete=models.CASCADE, related_name='orders')
    cook = models.ForeignKey(CookProfile, on_delete=models.CASCADE, related_name='orders')
    date = models.DateField(default=timezone.now)
    meal_type = models.CharField(max_length=10, choices=DailyMenu.MEAL_CHOICES, default='Both')
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='Pending')

    class Meta:
        unique_together = ('customer', 'date', 'meal_type')

    def __str__(self):
        return f"{self.customer.user.username} - {self.date} - {self.status}"

class Transaction(models.Model):
    TRANSACTION_TYPES = [('Credit', 'Credit'), ('Debit', 'Debit')]
    customer = models.ForeignKey(CustomerProfile, on_delete=models.CASCADE, related_name='transactions')
    cook = models.ForeignKey(CookProfile, on_delete=models.CASCADE, related_name='transactions', null=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    transaction_type = models.CharField(max_length=10, choices=TRANSACTION_TYPES)
    description = models.CharField(max_length=255)
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.transaction_type} of {self.amount} for {self.customer.user.username}"

class Poll(models.Model):
    cook = models.ForeignKey(CookProfile, on_delete=models.CASCADE, related_name='polls')
    question = models.CharField(max_length=255)
    date = models.DateField(default=timezone.now)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.question

class PollOption(models.Model):
    poll = models.ForeignKey(Poll, on_delete=models.CASCADE, related_name='options')
    option_text = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.option_text} ({self.poll.question})"

class PollVote(models.Model):
    poll_option = models.ForeignKey(PollOption, on_delete=models.CASCADE, related_name='votes')
    customer = models.ForeignKey(CustomerProfile, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('poll_option', 'customer')

    def __str__(self):
        return f"{self.customer.user.username} voted for {self.poll_option.option_text}"
