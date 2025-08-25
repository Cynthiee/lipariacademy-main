from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = 'accounts'

urlpatterns = [
    path('auth/', views.auth, name='auth'),
    path('registration/', views.registration, name='registration'),
    path('myaccount/', views.myaccount, name='myaccount'),
    path('404/', views.page_not_found, name='404')
]
