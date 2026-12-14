from django.urls import path

from . import views

urlpatterns = [
    path('create-success/', views.create_success, name='create_success'),
    path('create-error/', views.create_error, name='create_error'),
]
