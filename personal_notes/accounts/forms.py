# accounts/forms.py
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Profile

class CustomUserCreationForm(UserCreationForm):
    """
    Extended registration form with additional fields
    """
    email = forms.EmailField(
        # required=True,
        help_text="Required. Enter a valid email address."
    )
    first_name = forms.CharField(
        max_length=30, 
        required=True,
        help_text="Required. Enter your first name."
    )
    last_name = forms.CharField(
        max_length=30, 
        required=True,
        help_text="Required. Enter your last name."
    )
    
    # Additional profile fields
    bio = forms.CharField(
        widget=forms.Textarea(attrs={'rows': 3}),
        max_length=500,
        required=False,
        help_text="Optional. Tell us about yourself."
    )
    location = forms.CharField(
        max_length=30,
        required=False,
        help_text="Optional. Where are you from?"
    )
    birth_date = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={'type': 'date'}),
        help_text="Optional. Your birth date."
    )
    avatar = forms.CharField(
        max_length=2,
        initial='😊',
        help_text="Choose an emoji as your avatar (😊, 🚀, 🎨, 📚, etc.)"
    )

    class Meta:
        model = User
        fields = ('username', 'first_name', 'last_name', 'email', 'password1', 'password2')

    def save(self, commit=True):
        """
        Save user and create profile with additional information
        """
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        
        if commit:
            user.save()
            
            # Update or create profile with additional info
            profile, created = Profile.objects.get_or_create(user=user)
            profile.bio = self.cleaned_data.get('bio', '')
            profile.location = self.cleaned_data.get('location', '')
            profile.birth_date = self.cleaned_data.get('birth_date')
            profile.avatar = self.cleaned_data.get('avatar', '😊')
            profile.save()
            
        return user

class ProfileUpdateForm(forms.ModelForm):
    """
    Form for updating user profile information
    """
    class Meta:
        model = Profile
        fields = ['bio', 'location', 'birth_date', 'avatar', 'theme']
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 3}),
            'birth_date': forms.DateInput(attrs={'type': 'date'}),
        }