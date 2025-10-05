from django.urls import path
from .views import *

urlpatterns = [
    path('', home, name='home'),
    path('home/', home, name='home'),
    path('login/', loginUser, name='login'),
    path('logout/', logoutUser, name='logout'),
    path('register/', registerUser, name='register'),
    path('apply/<int:company_id>/', applyPage, name='apply'),
    path('jobseeker/', jobseeker_view, name='jobseeker'),
    path('hr/', hr_view, name='hr'),
    path('about/', about_view, name='about'),
    path('navbar/', navbar_view, name='navbar'),
    path('main/', main_view, name='main'),
]
