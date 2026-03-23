from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('signup/cook/', views.signup_cook, name='signup_cook'),
    path('signup/customer/', views.signup_customer, name='signup_customer'),
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    
    path('dashboard/', views.dashboard_router, name='dashboard'),
    
    # Cook URLs
    path('cook/dashboard/', views.cook_dashboard, name='cook_dashboard'),
    path('cook/requests/', views.manage_requests, name='manage_requests'),
    path('cook/customers/', views.manage_customers, name='manage_customers'),
    path('cook/menu/', views.manage_menu, name='manage_menu'),
    path('cook/deliveries/', views.track_deliveries, name='track_deliveries'),
    path('cook/polls/', views.cook_polls, name='cook_polls'),
    
    # Customer URLs
    path('customer/dashboard/', views.customer_dashboard, name='customer_dashboard'),
    path('customer/explore/', views.explore_cooks, name='explore_cooks'),
    path('customer/skip-meal/', views.skip_meal, name='skip_meal'),
    path('customer/wallet/', views.customer_wallet, name='customer_wallet'),
    path('customer/polls/', views.customer_polls, name='customer_polls'),
]
