# accounts/views.py
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.hashers import check_password
from .forms import CustomUserCreationForm, ProfileUpdateForm
from .models import Profile
from django.utils import timezone

def register(request):
    """
    Handle user registration with custom form
    """
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            # Save the user to database (includes profile creation)
            user = form.save()
            username = form.cleaned_data.get('username')
            
            # Show success message
            messages.success(
                request, 
                f'Account created for {username}! Welcome to Personal Notes! 🎉'
            )
            
            # Log the user in automatically
            login(request, user)
            
            # Redirect to home page
            return redirect('notes:home')
    else:
        form = CustomUserCreationForm()
    
    return render(request, 'accounts/register.html', {'form': form})

# def custom_login(request):
#     """
#     Custom login view to demonstrate the authentication process
#     """
#     if request.method == 'POST':
#         username = request.POST.get('username')
#         password = request.POST.get('password')
        
#         # STEP 1: Check if user exists
#         try:
#             user_exists = User.objects.get(username=username)
#             print(f"✅ User '{username}' found in database")
#         except User.DoesNotExist:
#             print(f"❌ User '{username}' not found in database")
#             messages.error(request, 'User does not exist!')
#             return render(request, 'accounts/custom_login.html')
        
#         # STEP 2: Verify password
#         password_correct = check_password(password, user_exists.password)
#         print(f"Password check result: {password_correct}")
        
#         if password_correct:
#             print(f"✅ Password correct for user '{username}'")
#         else:
#             print(f"❌ Password incorrect for user '{username}'")
#             messages.error(request, 'Incorrect password!')
#             return render(request, 'accounts/custom_login.html')
        
#         # STEP 3: Use Django's authenticate function (does the same as above)
#         user = authenticate(request, username=username, password=password)
        
#         if user is not None:
#             # STEP 4: Check if user account is active
#             if user.is_active:
#                 # STEP 5: Login the user (creates session)
#                 login(request, user)
                
#                 # Update last login time
#                 user.save()
                
#                 print(f"✅ User '{username}' logged in successfully")
#                 print(f"Session ID: {request.session.session_key}")
                
#                 messages.success(request, f'Welcome back, {user.get_full_name() or username}!')
#                 return redirect('notes:home')
#             else:
#                 messages.error(request, 'Your account is disabled!')
#         else:
#             messages.error(request, 'Invalid username or password!')
    
#     return render(request, 'accounts/custom_login.html')

def custom_logout(request):
    """
    Custom logout view with message
    """
    username = request.user.username if request.user.is_authenticated else 'User'
    logout(request)
    messages.success(request, f'👋 Goodbye {username}! You have been logged out successfully.')
    return redirect('notes:home')

@login_required
def profile(request):
    """
    Display user profile information
    """
    # Ensure user has a profile
    profile, created = Profile.objects.get_or_create(user=request.user)
    
    # Show session information for learning
    session_info = {
        'session_key': request.session.session_key,
        'session_data': dict(request.session),
        'user_id_in_session': request.session.get('_auth_user_id'),
        'session_expiry': request.session.get_expiry_date(),
    }
    
    return render(request, 'accounts/profile.html', {
        'profile': profile,
        'user': request.user,
        'session_info': session_info
    })

@login_required
def edit_profile(request):
    """
    Allow users to edit their profile
    """
    profile, created = Profile.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        form = ProfileUpdateForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your profile has been updated successfully!')
            return redirect('accounts:profile')
    else:
        form = ProfileUpdateForm(instance=profile)
    
    return render(request, 'accounts/edit_profile.html', {'form': form})

def session_demo(request):
    """
    Demonstrate how sessions work
    """
    # Store some data in session
    if 'visit_count' not in request.session:
        request.session['visit_count'] = 0
    
    request.session['visit_count'] += 1
    request.session['last_visit'] = str(timezone.now())
    
    session_data = {
        'session_key': request.session.session_key,
        'visit_count': request.session['visit_count'],
        'last_visit': request.session.get('last_visit'),
        'user_id': request.session.get('_auth_user_id'),
        'is_authenticated': request.user.is_authenticated,
        'username': request.user.username if request.user.is_authenticated else 'Anonymous'
    }
    
    return render(request, 'accounts/session_demo.html', {'session_data': session_data})