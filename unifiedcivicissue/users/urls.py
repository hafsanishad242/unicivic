from django.urls import path
from django.contrib.auth.views import LogoutView
from django.contrib.auth import views as auth_views
from . import views
app_name = 'users'
urlpatterns = [
    path('register/', views.user_register, name='register'),    # ✅ If registration is enabled
    path('login/', auth_views.LoginView.as_view(template_name='users/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),
    path('manage-users/', views.manage_users, name='manage_users'),
]
