# users/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('register/',           views.register_view,    name='register'),
    path('login/',              views.login_view,        name='login'),
    path('logout/',             views.logout_view,       name='logout'),
    path('profile/',            views.profile_view,      name='profile'),
    path('dashboard/admin/',    views.admin_dashboard,   name='admin_dashboard'),
    path('dashboard/organizer/',views.organizer_dashboard, name='organizer_dashboard'),
    path('dashboard/user/',     views.user_dashboard,    name='user_dashboard'),
    path('manage/users/',       views.manage_users,      name='manage_users'),
    path('manage/users/<int:user_id>/role/', views.toggle_user_role, name='toggle_user_role'),
]
