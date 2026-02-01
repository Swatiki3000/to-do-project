from django import views
from django.urls import path
from .views import *

urlpatterns = [
    path('', home, name='home'),
    path('add/', add, name='add'),
    path('complete/', complete, name='complete'),   
    path('trash/', trash, name='trash'),
    path('about/', about, name='about'),
    path('update/<int:pk>/', update, name='update'),    
    path('delete/<int:pk>/', delete_, name='delete'),    
    path('delete_permanent/<int:pk>/', delete_permanent, name='delete_permanent'),    
    path('restore/<int:pk>/', restore, name='restore'),
    path('delete_all/', delete_all, name='delete_all'),
    path('completed/<int:pk>/', completed, name='completed'),
    path('restore_all/', restore_all, name='restore_all'),
    path('delete-all-completed/', delete_all_completed, name='delete_all_completed'),
    path('complete_all/', Complete_All, name='complete_all'),

]