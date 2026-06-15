from django.contrib import admin
from django.urls import path
from store import views

from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

     path('', views.index_page, name='home'),

     
     

    path('index-page/', views.index_page, name='index-page'),
    path('products/', views.products, name='products'),
    path('product-details/', views.product_details, name='product-details'),
    path('cart/', views.cart, name='cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('profile/', views.profile, name='profile'),
    path('wishlist/', views.wishlist, name='wishlist'),
    path('orders/', views.orders, name='orders'),
    path('order-success/', views.order_success, name='order-success'),
    path('contact/', views.contact, name='contact'),
    path('about/', views.about, name='about'),
    path('track-order/', views.track_order, name='track-order'),
    path('login-page/', views.login_page, name='login_page'),
    path('forgot-password/', views.forgot_password, name='forgot-password'),
    path('signup/', views.signup_page, name='signup'),
    path('logout/', views.logout_user, name='logout'),
    
]

urlpatterns += static(
    settings.MEDIA_URL,
    document_root=settings.MEDIA_ROOT
)