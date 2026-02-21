from django.urls import path, include
from django.contrib.auth import views as auth_views
from django.contrib import admin
from demoekzamen import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('', views.home, name='home'),
    path('my_applications/', views.my_applications, name='my_applications'),
    path('create/', views.create_application, name='create_application'),
]