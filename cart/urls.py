from django.contrib import admin
from.views import*
from django.urls import path,include
from django.conf import settings
from django.conf.urls.static import static
from . import views
urlpatterns = [
   
    path('',viewdata),
    path('index',viewdata),
    path('product/<int:id>',product_detail),
    path('cart',cart),
    path('delete/<int:id>',delet),
    path('checkout',checkout),
    # path('place-order',place_order),
    path('order_success/<int:order_id>',order_success ),
    path('wishlist',wishlist_view),
    path('remove/<int:item_id>',remove_from_wishlist),
    path('add-to-wishlist/<int:product_id>', add_to_wishlist),

   
]