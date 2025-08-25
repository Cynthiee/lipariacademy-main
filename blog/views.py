from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

# Create your views here.
def blog(request):
    return render(request, 'blog/blog.html')

def blog_details(request):
    return render(request, 'blog/blog_details.html')

def gallery(request):
    return render(request, 'blog/gallery.html')