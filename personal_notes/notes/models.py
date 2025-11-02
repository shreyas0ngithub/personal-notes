# notes/models.py
from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
from django.utils import timezone

class Note(models.Model):
    """
    Personal notes model - each note belongs to a specific user
    """
    # CRITICAL: Link each note to a user (Data Protection!)
    owner = models.ForeignKey(
        User, 
        on_delete=models.CASCADE,  # If user deleted, delete their notes
        related_name='notes'       # Access: user.notes.all()
    )
    
    # Essential fields
    title = models.CharField(max_length=200)
    content = models.TextField(default='')
    category = models.CharField(
        max_length=20, 
        choices=[
            ('personal', '📝 Personal'),
            ('work', '💼 Work'), 
            ('study', '📚 Study'),
            ('ideas', '💡 Ideas'),
        ], 
        default='personal'
    )
    
    # Timestamps
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(default=timezone.now)
    
    class Meta:
        ordering = ['-updated_at']  # Newest first
    
    def __str__(self):
        return f"{self.title} - by {self.owner.username}"
    
    def get_absolute_url(self):
        return reverse('notes:detail', kwargs={'pk': self.pk})