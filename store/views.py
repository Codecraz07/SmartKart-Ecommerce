from django.shortcuts import render
from .models import Product

from django.shortcuts import render, redirect
from django.contrib.auth.models import User

from django.shortcuts import render, redirect

from .models import Profile


def index_page(request):
    return render(request, 'index-page.html')

def products(request):

    products = Product.objects.all()

    return render(
        request,
        'products.html',
        {
            'products': products
        }
    )

def product_details(request):
    return render(request, 'product-details.html')

def cart(request):
    return render(request, 'cart.html')

def checkout(request):
    return render(request, 'checkout.html')

def profile(request):

    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    if request.method == "POST":

        if request.FILES.get("profile_pic"):

            profile.image = request.FILES["profile_pic"]

            profile.save()

    return render(
        request,
        'profile.html',
        {
            'profile': profile
        }
    )

def wishlist(request):
    return render(request, 'wishlist.html')

def orders(request):
    return render(request, 'orders.html')


def order_success(request):
    return render(request, 'order-success.html')

def contact(request):
    return render(request, 'contact.html')

def about(request):
    return render(request, 'about.html')

def track_order(request):
    return render(request, 'track-order.html')

from django.contrib.auth import authenticate, login

def login_page(request):

    if request.method == "POST":

        email = request.POST.get("email")
        password = request.POST.get("password")

        print("EMAIL =", email)
        print("PASSWORD =", password)

        user = authenticate(
            request,
            username=email,
            password=password
        )

        if user is not None:
            print("LOGIN SUCCESS")
            login(request, user)
            return redirect('/index-page/')

        else:
            print("LOGIN FAILED")

    return render(request, 'login-page.html')

def forgot_password(request):
    return render(request, 'forgot-password.html')

def signup_page(request):

    if request.method == "POST":
        fullname = request.POST.get("fullname")
        email = request.POST.get("email")
        password = request.POST.get("password")

        if not User.objects.filter(username=email).exists():

            User.objects.create_user(
                username=email,
                email=email,
                password=password,
                first_name=fullname
            )

            return redirect('/login-page/')

    return render(request, 'signup.html')


from django.contrib.auth import logout
from django.shortcuts import redirect

def logout_user(request):
    logout(request)
    return redirect('login_page')