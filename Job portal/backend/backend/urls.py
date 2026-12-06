from django.urls import path
from django.contrib import admin
from .views import hello_api

urlpatterns = [
    path('admin/', admin.site.urls),
    path('hello/', hello_api, name='hello_api'),
]