from django.urls import path
from . import views

app_name = 'events'

urlpatterns = [
    path('events/', views.events, name='events'),
    path('event_details/', views.event_details, name='event_details'),
]
