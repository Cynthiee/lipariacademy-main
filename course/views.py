from django.shortcuts import render

def classes(request):
    return render(request, 'course/class.html')

def class_details(request):
    return render(request, 'course/class_details.html')
