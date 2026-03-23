from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login as auth_login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import CookProfile, CustomerProfile, SubscriptionRequest, DailyMenu, Order, Transaction, Poll, PollOption, PollVote
from .forms import CookSignUpForm, CustomerSignUpForm, DailyMenuForm, AddBalanceForm, PollForm
from decimal import Decimal

def home_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    return redirect('login')

def signup_cook(request):
    if request.method == 'POST':
        form = CookSignUpForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            CookProfile.objects.create(
                user=user, 
                description=form.cleaned_data.get('description', ''),
                monthly_subscription_price=form.cleaned_data.get('monthly_subscription_price', 1500.00)
            )
            messages.success(request, 'Cook account created successfully! Please login.')
            return redirect('login')
    else:
        form = CookSignUpForm()
    return render(request, 'registration/signup.html', {'form': form, 'role': 'Cook'})

def signup_customer(request):
    if request.method == 'POST':
        form = CustomerSignUpForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            CustomerProfile.objects.create(user=user)
            messages.success(request, 'Customer account created successfully! Please login.')
            return redirect('login')
    else:
        form = CustomerSignUpForm()
    return render(request, 'registration/signup.html', {'form': form, 'role': 'Customer'})

@login_required
def dashboard_router(request):
    if hasattr(request.user, 'cook_profile'):
        return redirect('cook_dashboard')
    elif hasattr(request.user, 'customer_profile'):
        return redirect('customer_dashboard')
    return redirect('login')

# ---- COOK VIEWS ----
@login_required
def cook_dashboard(request):
    cook = getattr(request.user, 'cook_profile', None)
    if not cook: return redirect('customer_dashboard')
    
    total_customers = CustomerProfile.objects.filter(current_cook=cook).count()
    low_balance = CustomerProfile.objects.filter(current_cook=cook, balance__lt=100).count()
    today = timezone.now().date()
    delivered_today = Order.objects.filter(cook=cook, date=today, status='Delivered').count()
    pending_customers = CustomerProfile.objects.filter(current_cook=cook, is_active=True).count() - Order.objects.filter(cook=cook, date=today, status__in=['Delivered', 'Skipped']).count()
    pending_requests = SubscriptionRequest.objects.filter(cook=cook, status='Pending').count()
    
    return render(request, 'cook/dashboard.html', {
        'total_customers': total_customers, 'low_balance': low_balance,
        'delivered_today': delivered_today, 'pending_customers': pending_customers,
        'pending_requests': pending_requests
    })

@login_required
def manage_requests(request):
    cook = getattr(request.user, 'cook_profile', None)
    if not cook: return redirect('customer_dashboard')
    
    requests = SubscriptionRequest.objects.filter(cook=cook, status='Pending').order_by('-date_requested')
    if request.method == 'POST':
        req_id = request.POST.get('request_id')
        action = request.POST.get('action')
        sub_req = get_object_or_404(SubscriptionRequest, id=req_id, cook=cook)
        
        if action == 'Approve':
            sub_req.status = 'Approved'
            sub_req.save()
            cust = sub_req.customer
            cust.current_cook = cook
            cust.per_meal_price = round(cook.monthly_subscription_price / Decimal('30.0'), 2)
            cust.save()
            messages.success(request, f'Approved {cust.user.username}!')
        elif action == 'Reject':
            sub_req.status = 'Rejected'
            sub_req.save()
            messages.success(request, f'Rejected request from {sub_req.customer.user.username}.')
        return redirect('manage_requests')
    return render(request, 'cook/requests.html', {'requests': requests})

@login_required
def manage_customers(request):
    cook = getattr(request.user, 'cook_profile', None)
    if not cook: return redirect('customer_dashboard')
    
    customers = CustomerProfile.objects.filter(current_cook=cook)
    if request.method == 'POST':
        action = request.POST.get('action')
        customer_id = request.POST.get('customer_id')
        customer = get_object_or_404(CustomerProfile, id=customer_id, current_cook=cook)
        
        if action == 'add_balance':
            amount = Decimal(request.POST.get('amount', 0))
            if amount > 0:
                customer.balance += amount
                customer.save()
                Transaction.objects.create(customer=customer, cook=cook, amount=amount, transaction_type='Credit', description='Added by Cook')
                messages.success(request, f'Added ₹{amount} to {customer.user.username}')
        
        elif action == 'edit':
            customer.is_active = request.POST.get('is_active') == 'on'
            pause_date = request.POST.get('pause_until')
            customer.subscription_paused_until = pause_date if pause_date else None
            per_meal_price_val = request.POST.get('per_meal_price')
            if per_meal_price_val:
                customer.per_meal_price = Decimal(per_meal_price_val)
            customer.save()
            messages.success(request, f'Updated settings for {customer.user.username}')
            
        elif action == 'remove':
            customer.current_cook = None
            customer.save()
            SubscriptionRequest.objects.filter(customer=customer, cook=cook).update(status='Rejected')
            messages.success(request, f'Removed {customer.user.username} from your list.')
            
        return redirect('manage_customers')
    return render(request, 'cook/customers.html', {'customers': customers, 'cook': cook})

@login_required
def manage_menu(request):
    cook = getattr(request.user, 'cook_profile', None)
    if not cook: return redirect('customer_dashboard')
    
    menus = DailyMenu.objects.filter(cook=cook).order_by('-date')
    if request.method == 'POST':
        action = request.POST.get('action', 'add')
        if action == 'add':
            form = DailyMenuForm(request.POST)
            if form.is_valid():
                menu = form.save(commit=False)
                menu.cook = cook
                menu.save()
                messages.success(request, 'Menu added successfully!')
                return redirect('manage_menu')
        elif action == 'delete':
            menu_id = request.POST.get('menu_id')
            menu = get_object_or_404(DailyMenu, id=menu_id, cook=cook)
            menu.delete()
            messages.success(request, 'Menu deleted successfully.')
            return redirect('manage_menu')
    else:
        form = DailyMenuForm(initial={'date': timezone.now().date()})
    return render(request, 'cook/menu.html', {'form': form, 'menus': menus})

@login_required
def track_deliveries(request):
    cook = getattr(request.user, 'cook_profile', None)
    if not cook: return redirect('customer_dashboard')
    
    today = timezone.now().date()
    customers = CustomerProfile.objects.filter(current_cook=cook, is_active=True)
    deliveries = []
    
    for c in customers:
        if c.is_paused(): continue
        order = Order.objects.filter(customer=c, cook=cook, date=today).first()
        status = order.status if order else 'Pending'
        deliveries.append({'customer': c, 'status': status})
        
    if request.method == 'POST':
        customer_id = request.POST.get('customer_id')
        action = request.POST.get('action')
        customer = get_object_or_404(CustomerProfile, id=customer_id, current_cook=cook)
        
        per_meal_price = customer.per_meal_price if customer.per_meal_price else round(cook.monthly_subscription_price / Decimal('30.0'), 2)
        
        if action == 'Delivered':
            if customer.balance >= per_meal_price:
                customer.balance -= per_meal_price
                customer.save()
                Order.objects.update_or_create(customer=customer, cook=cook, date=today, defaults={'status': 'Delivered', 'meal_type': 'Both'})
                Transaction.objects.create(customer=customer, cook=cook, amount=per_meal_price, transaction_type='Debit', description=f'Meal delivered on {today}')
                messages.success(request, f'Marked delivered for {customer.user.username} (-₹{per_meal_price:.2f})')
            else:
                messages.error(request, f'Insufficient balance for {customer.user.username}')
        return redirect('track_deliveries')

    return render(request, 'cook/deliveries.html', {'deliveries': deliveries, 'today': today})

@login_required
def cook_polls(request):
    cook = getattr(request.user, 'cook_profile', None)
    if not cook: return redirect('customer_dashboard')
    
    polls = Poll.objects.filter(cook=cook).order_by('-date')
    if request.method == 'POST':
        action = request.POST.get('action', 'add')
        if action == 'add':
            form = PollForm(request.POST)
            if form.is_valid():
                poll = form.save(commit=False)
                poll.cook = cook
                poll.save()
                PollOption.objects.create(poll=poll, option_text=form.cleaned_data['option1'])
                PollOption.objects.create(poll=poll, option_text=form.cleaned_data['option2'])
                if form.cleaned_data.get('option3'): PollOption.objects.create(poll=poll, option_text=form.cleaned_data['option3'])
                if form.cleaned_data.get('option4'): PollOption.objects.create(poll=poll, option_text=form.cleaned_data['option4'])
                messages.success(request, 'Poll created!')
                return redirect('cook_polls')
        elif action == 'delete':
            poll_id = request.POST.get('poll_id')
            poll = get_object_or_404(Poll, id=poll_id, cook=cook)
            poll.delete()
            messages.success(request, 'Poll deleted successfully.')
            return redirect('cook_polls')
    else:
        form = PollForm()
    return render(request, 'cook/polls.html', {'polls': polls, 'form': form})

# ---- CUSTOMER VIEWS ----
@login_required
def customer_dashboard(request):
    customer = getattr(request.user, 'customer_profile', None)
    if not customer: return redirect('cook_dashboard')
    
    if not customer.current_cook:
        return redirect('explore_cooks')
        
    today = timezone.now().date()
    cook = customer.current_cook
    today_menu = DailyMenu.objects.filter(cook=cook, date=today).first()
    order = Order.objects.filter(customer=customer, cook=cook, date=today).first()
    per_meal_price = customer.per_meal_price if customer.per_meal_price else round(cook.monthly_subscription_price / Decimal('30.0'), 2)
    
    return render(request, 'customer/dashboard.html', {
        'customer': customer, 'cook': cook, 'per_meal_price': per_meal_price,
        'today_menu': today_menu, 'order': order, 'today': today
    })

@login_required
def explore_cooks(request):
    customer = getattr(request.user, 'customer_profile', None)
    if not customer: return redirect('cook_dashboard')
    
    if customer.current_cook:
        return redirect('customer_dashboard')
        
    cooks = CookProfile.objects.all()
    pending_request = SubscriptionRequest.objects.filter(customer=customer, status='Pending').first()
    
    if request.method == 'POST':
        cook_id = request.POST.get('cook_id')
        cook = get_object_or_404(CookProfile, id=cook_id)
        if not pending_request:
            SubscriptionRequest.objects.create(customer=customer, cook=cook, status='Pending')
            messages.success(request, f'Applied to {cook.user.username}! Waiting for approval.')
        return redirect('explore_cooks')
        
    return render(request, 'customer/explore.html', {'cooks': cooks, 'pending_request': pending_request})

@login_required
def skip_meal(request):
    customer = getattr(request.user, 'customer_profile', None)
    if request.method == 'POST' and customer and customer.current_cook:
        today = timezone.now().date()
        order, created = Order.objects.get_or_create(customer=customer, cook=customer.current_cook, date=today, defaults={'status': 'Skipped'})
        if not created and order.status == 'Pending':
            order.status = 'Skipped'
            order.save()
            messages.success(request, 'Meal skipped for today. No deduction will be made.')
        elif created:
            messages.success(request, 'Meal skipped for today.')
        else:
            messages.error(request, 'Cannot skip meal at this stage.')
    return redirect('customer_dashboard')

@login_required
def customer_wallet(request):
    customer = getattr(request.user, 'customer_profile', None)
    if not customer: return redirect('cook_dashboard')
    
    transactions = customer.transactions.all().order_by('-date')
    return render(request, 'customer/wallet.html', {'customer': customer, 'transactions': transactions})

@login_required
def customer_polls(request):
    customer = getattr(request.user, 'customer_profile', None)
    if not customer or not customer.current_cook: return redirect('cook_dashboard')
    
    active_polls = Poll.objects.filter(cook=customer.current_cook, is_active=True)
    voted_polls_ids = PollVote.objects.filter(customer=customer).values_list('poll_option__poll_id', flat=True)
    
    if request.method == 'POST':
        option_id = request.POST.get('option_id')
        option = get_object_or_404(PollOption, id=option_id, poll__cook=customer.current_cook)
        if option.poll.id not in voted_polls_ids:
            PollVote.objects.create(customer=customer, poll_option=option)
            messages.success(request, 'Your vote has been recorded!')
        return redirect('customer_polls')
    return render(request, 'customer/polls.html', {'polls': active_polls, 'voted_polls_ids': voted_polls_ids})
