from django.shortcuts import render

# Create your views here.
def cart(request):
    return render(request, 'shop/cart.html')

def checkout(request):
    return render(request, 'shop/checkout.html')

def shop_details(request):
    return render(request, 'shop/shop_details.html')

def shop_right_sidebar(request):
    return render(request, 'shop/shop_right_sidebar.html')

def wishlist(request):
    return render(request, 'shop/wishlist.html')