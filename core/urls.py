from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('why-choose-us/', views.why_choose_us, name='why_choose_us'),
    path('team/', views.team, name='team'),
    path('team-details/', views.team_details, name='team_details'),
    path('contact/', views.contact, name='contact'),
    path('service_details/', views.service_details, name='service_details')

]
