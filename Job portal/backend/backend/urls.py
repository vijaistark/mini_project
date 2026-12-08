from django.urls import path
from django.contrib import admin
from .views import basic_login, hello_api, register_user

urlpatterns = [
    path('admin/', admin.site.urls),
    path('hello/', hello_api, name='hello_api'),
    path('register', register_user),
    path('login', basic_login)

]