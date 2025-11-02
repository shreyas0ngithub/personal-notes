# notes/views.py
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404
from .models import Note

def home(request):
    """Home page - shows notes if logged in"""
    if request.user.is_authenticated:
        # CRITICAL: Only show user's own notes (Data Protection!)
        user_notes = Note.objects.filter(owner=request.user)[:5]  # Recent 5
        notes_count = Note.objects.filter(owner=request.user).count()
        
        return render(request, 'notes/home.html', {
            'user_notes': user_notes,
            'notes_count': notes_count
        })
    return render(request, 'notes/home.html')

@login_required
def note_list(request):
    """List all user's notes"""
    # CRITICAL: Only user's notes!
    notes = Note.objects.filter(owner=request.user)
    return render(request, 'notes/note_list.html', {'notes': notes})

@login_required
def note_create(request):
    """Create new note"""
    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')
        category = request.POST.get('category', 'personal')
        
        # CRITICAL: Set current user as owner!
        note = Note.objects.create(
            owner=request.user,  # This protects the data!
            title=title,
            content=content,
            category=category
        )
        
        messages.success(request, f'Note "{title}" created successfully!')
        return redirect('notes:detail', pk=note.pk)
    
    return render(request, 'notes/note_create.html')

@login_required
def note_detail(request, pk):
    """View single note - with ownership check!"""
    try:
        # CRITICAL: Only get note if user owns it!
        note = Note.objects.get(pk=pk, owner=request.user)
    except Note.DoesNotExist:
        messages.error(request, "Note not found or you don't have permission!")
        return redirect('notes:note_list')
    
    return render(request, 'notes/note_detail.html', {'note': note})

@login_required
def note_delete(request, pk):
    """Delete note - with ownership check!"""
    try:
        # CRITICAL: Only delete if user owns it!
        note = Note.objects.get(pk=pk, owner=request.user)
    except Note.DoesNotExist:
        messages.error(request, "Note not found or you don't have permission!")
        return redirect('notes:note_list')
    
    if request.method == 'POST':
        title = note.title
        note.delete()
        messages.success(request, f'Note "{title}" deleted successfully!')
        return redirect('notes:note_list')
    
    return render(request, 'notes/note_delete.html', {'note': note})