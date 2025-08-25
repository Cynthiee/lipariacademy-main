from django.urls import path
from . import views

app_name = 'course'

urlpatterns = [
    path('classes/', views.classes, name='classes'),
    path('class_details/', views.class_details, name='class_details')
]
