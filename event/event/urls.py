from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('event/<int:event_id>/', views.event_detail, name='event_detail'),
    path('event/<int:event_id>/book/', views.book_event, name='book_event'),
    path('event/<int:event_id>/cancel/', views.cancel_booking, name='cancel_booking'),
    path('dashboard/', views.user_dashboard, name='user_dashboard'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('admin/dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin/events/', views.manage_events, name='manage_events'),
    path('admin/events/add/', views.add_event, name='add_event'),
    path('admin/events/<int:event_id>/edit/', views.edit_event, name='edit_event'),
    path('admin/events/<int:event_id>/delete/', views.delete_event, name='delete_event'),
    path('admin/bookings/', views.manage_bookings, name='manage_bookings'),
    path('admin/users/', views.manage_users, name='manage_users'),
]
