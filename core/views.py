from django.shortcuts import render

# Create your views here.

def home(request):
    return render(request, 'pages/index.html')

def about(request):
    return render(request, 'pages/about.html')

def why_choose_us(request):
    return render(request, 'pages/why_choose_us.html')

def team(request):
    return render(request, 'pages/team.html')

def team_details(request):
    return render(request, 'pages/team_details.html')

def contact(request):
    return render(request, 'pages/contact.html')

def service_details(request):
    return render(request, 'pages/contact.html')
