from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('goal/', views.update_goal, name='update_goal'),
    path('add-entry/', views.add_entry, name='add_entry'),
    path('add-food/', views.add_food, name='add_food'),
    path('edit/<int:entry_id>/', views.edit_entry, name='edit_entry'),
    path('delete/<int:entry_id>/', views.delete_entry, name='delete_entry'),
]
