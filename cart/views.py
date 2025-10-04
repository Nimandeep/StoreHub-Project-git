from django.shortcuts import render,redirect,HttpResponse
from django.conf import settings
from django.conf.urls.static import static
from.models import*
from django.contrib import messages

# Create your views here.
# def index(request):
#     return render(request,'index.html')

def viewdata(request):
    dd=product.objects.all()
    itm = CartItem.objects.filter(user=request.user).count()
    itmm = WishlistItem.objects.filter(user=request.user).count()
    return render(request,'index.html',{'dd':dd,'itm':itm,'itmm':itmm})


def product_detail(request,id):
   dd= product.objects.get(id=id)
   print('-----------------------')
   if request.method =='POST':
       print('--------------===================----------------')
       qty=int(request.POST['qty'])
       x=CartItem(product=dd,quantity=qty,user=request.user)
       x.save()
       return redirect(cart)
   return render(request,'product_detail.html',{'dd':dd})


def cart(request):
    cart_items=CartItem.objects.filter(user=request.user)
    total_price=sum(item.product.Price * item.quantity for item in cart_items)

    return render(request,'cart_detail.html',{'cart_items':cart_items,'total_price':total_price})


def delet(request,id):
    # dd= product.objects.get(id=id)
    dd = CartItem.objects.get(id=id, user=request.user)
    dd.delete()
    return redirect(cart)


def checkout(request):
    cart_items = CartItem.objects.filter(user=request.user)
    cart_total = sum(item.product.Price * item.quantity for item in cart_items)
    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        address = request.POST.get('address')
        city = request.POST.get('city')
        postal_code = request.POST.get('postal_code')
        payment_method = request.POST.get('payment_method')

        cart_items = CartItem.objects.filter(user=request.user)
        # if not cart_items.exists():
        #     messages.error(request, "Your cart is empty.")
        #     return redirect(cart)

        total = sum(item.product.Price * item.quantity for item in cart_items)

        # Create the order
        order = Order.objects.create(
            user=request.user,
            full_name=full_name,
            email=email,
            address=address,
            city=city,
            postal_code=postal_code,
            payment_method=payment_method,
            total_price=total
        )

        # Create OrderItems
        for item in cart_items:
            OrderItem.objects.create(
                order=order,
                product=item.product,
                quantity=item.quantity,
                price=item.product.Price
            )

        # Clear the cart
        cart_items.delete()

        messages.success(request, "Your order has been placed successfully!")
        return redirect(order_success, order_id=order.id)  # ✅ correct


        return redirect('order_success')
    return render(request, 'checkout.html', {
        'cart_items': cart_items,
        'cart_total': cart_total
    })


# def place_order(request):
#     if request.method == 'POST':
#         full_name = request.POST.get('full_name')
#         email = request.POST.get('email')
#         address = request.POST.get('address')
#         city = request.POST.get('city')
#         postal_code = request.POST.get('postal_code')
#         payment_method = request.POST.get('payment_method')

#         cart_items = CartItem.objects.filter(user=request.user)
#         if not cart_items.exists():
#             messages.error(request, "Your cart is empty.")
#             return redirect(cart)

#         total = sum(item.product.Price * item.quantity for item in cart_items)

#         # Create the order
#         order = Order.objects.create(
#             user=request.user,
#             full_name=full_name,
#             email=email,
#             address=address,
#             city=city,
#             postal_code=postal_code,
#             payment_method=payment_method,
#             total_price=total
#         )

#         # Create OrderItems
#         for item in cart_items:
#             OrderItem.objects.create(
#                 order=order,
#                 product=item.product,
#                 quantity=item.quantity,
#                 price=item.product.Price
#             )

#         # Clear the cart
#         cart_items.delete()

#         messages.success(request, "Your order has been placed successfully!")
#         return redirect('order_success', order_id=order.id)  # ✅ correct


#     return redirect('checkout')

from django.shortcuts import get_object_or_404
def order_success(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'order_success.html', {'order': order})


from cart.models import CartItem

# @login_required
def cart_details(request):
    cart_items = CartItem.objects.filter(user=request.user)  # ✅ this filters user-specific items
    total = sum(item.product.Price * item.quantity for item in cart_items)

    context = {
        'cart_items': cart_items,
        'total': total,
        'subtotal': total  # or however you're using subtotal
    }
    return render(request, 'cart_detail.html', context)


  # your wishlist model

def wishlist_view(request):
    wishlist_items = WishlistItem.objects.filter(user=request.user)
    
    
    # product = get_object_or_404(product, id=id)
    # # Create wishlist item if it doesn't exist already
    # WishlistItem.objects.get_or_create(user=request.user, product=product)
    # return redirect('wishlist')
    return render(request, 'wishlist.html', {'wishlist_items': wishlist_items})
    # return render(request,'wishlist.html')

def add_to_wishlist(request, product_id):
    products = get_object_or_404(product, id=product_id)
    WishlistItem.objects.get_or_create(user=request.user, product=products)
    wishlist_items = WishlistItem.objects.filter(user=request.user)
    # return HttpResponse("Added to wishlist")
    return render(request,'wishlist.html',{'wishlist_items':wishlist_items})
def remove_from_wishlist(request, item_id):
    item=WishlistItem.objects.filter(id=item_id,user=request.user)
    item.delete()
    return redirect(wishlist_view)