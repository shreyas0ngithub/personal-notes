# notes/urls.py
from django.urls import path
from . import views

app_name = 'notes'  # This creates the 'notes' namespace

urlpatterns = [
    path('', views.home, name='home'),
    path('notes/', views.note_list, name='list'),           # /notes/
    path('notes/create/', views.note_create, name='create'), # /notes/create/
    path('notes/<int:pk>/', views.note_detail, name='detail'), # /notes/1/
    path('notes/<int:pk>/delete/', views.note_delete, name='delete'), # /notes/1/delete/
]