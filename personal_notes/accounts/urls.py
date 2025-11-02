# accounts/urls.py
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = 'accounts'

urlpatterns = [
    # Registration
    path('register/', views.register, name='register'),
    
    # Login (using Django's built-in LoginView)
    path('login/', auth_views.LoginView.as_view(template_name='accounts/login.html'), name='login'),
    
    # Logout (using Django's built-in LogoutView)
    # path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    # Profile management
    path('profile/', views.profile, name='profile'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),

    # Logout - FIXED to use custom logout
    path('logout/', views.custom_logout, name='logout'),

    # Session demo
    path('session-demo/', views.session_demo, name='session_demo'),
]