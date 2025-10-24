"""
URL configuration for fitnesshub project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from myapp import views
from django.conf import settings
from django.conf.urls.static import static



urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.register, name='register'),
    path('admin_login/', views.admin_login, name='admin_login'),
    path('user_login/', views.user_login, name='user_login'),
    path('home/', views.home, name='home'),
    path('admin_dashboard/', views.admin_dashboard, name='admin_dashboard'),
     path('profile/', views.profile, name='profile'),
     path('login/',views.logout),
    path('edit_goal/', views.edit_goal, name='edit_goal'),

    path('submit_review/', views.submit_review, name='submit_review'),
    path('user_profiles/', views.display_user_profile, name='display_user_profile'),


    path('reviews/', views.view_reviews, name='view_reviews'),
    path('announcements/', views.announcements_board, name='announcements'),
    path('announcements/add/', views.add_announcement, name='add_announcement'),
path('monthly-summary/', views.monthly_summary_view, name='monthly_summary'),
path('add-summary/', views.add_monthly_summary, name='add_monthly_summary'),

path('diet-progress/', views.student_diet_list, name='student_diet_list'),
path('diet-progress/<int:user_id>/', views.diet_progress_detail, name='diet_progress_detail'),
path('add-diet-progress/', views.add_diet_progress, name='add_diet_progress'),

path('delete-user/<int:pk>/', views.delete_user_profile, name='delete_user_profile'),
path('summary/delete/<int:pk>/', views.delete_summary, name='delete_summary'),
    path('reviews/delete/<int:review_id>/', views.delete_review, name='delete_review'),
path('userprofile/delete/<int:user_id>/', views.delete_userprofile, name='delete_userprofile'),



]












