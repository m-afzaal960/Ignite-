from django.contrib import admin
from django.urls import path
from . import views

urlpatterns=[
    path('', views.login, name='login'),
    path('register/', views.register, name="register"),
    path('dashboard/', views.dashboard, name="dashboard"),
    path('get_shopify_data/', views.get_shopify_data, name="get_shopify_data")

]