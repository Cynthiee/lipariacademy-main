from django.shortcuts import render

# Create your views here.
def events(request):
    return render(request, 'events/events.html')

def event_details(request):
    return render(request, 'events/event_details.html')