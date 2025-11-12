# website/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('features/', views.features_page, name='features'),
    path('pricing/', views.pricing_page, name='pricing'),
    path('about/', views.about_page, name='about'),
    path('contact/', views.contact_page, name='contact'),
    path('start-trial/', views.start_trial, name='start_trial'),
]