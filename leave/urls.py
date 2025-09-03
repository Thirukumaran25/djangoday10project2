# leaves/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('', views.leave_list, name='leave_list'),
    path('create/', views.leave_create, name='leave_create'),
    path('edit/<int:pk>/', views.leave_edit, name='leave_edit'),
    path('delete/<int:pk>/', views.leave_delete, name='leave_delete'),
    path('approve/<int:pk>/', views.approve_leave, name='approve_leave'),
    path('reject/<int:pk>/', views.reject_leave, name='reject_leave'),
    path('login/', views.login_view, name='login_view'),
    path('logout/', views.logout_view, name='logout_view'),
]