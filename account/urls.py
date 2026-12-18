from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_field, name='register'),
    path('login/', views.login_field, name='login'),
    path('logout/', views.logout_field, name='logout')
]
