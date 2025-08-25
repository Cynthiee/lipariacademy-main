from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages


# Create your views here.
def auth(request):
    return render(request, 'accounts/auth.html')

def registration(request):
   return render(request, 'accounts/registration.html')

def myaccount(request):
    return render(request, 'accounts/myaccount.html')

def page_not_found(request):
    return render(request, 'accounts/404.html')
