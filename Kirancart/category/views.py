from django.shortcuts import render
from .models import Category
from django.contrib.auth.decorators import login_required
from .models import Product, Order, OrderItem,Wishlist,Review
from django.core.paginator import Paginator


def home(request):
    categories = Category.objects.all()
    return render(request, "category/home.html", {
        "categories": categories
    })


from django.shortcuts import get_object_or_404

def subcategory_list(request, slug):
    category = get_object_or_404(Category, slug=slug)

    return render(request, "category/subcategories.html", {
        "category": category
    })


from .models import SubCategory

def product_list(request, slug):
    subcategory = SubCategory.objects.get(slug=slug)

    products = Product.objects.filter(subcategory=subcategory)

    # min_price = request.GET.get("min")
    # max_price = request.GET.get("max")

    # if min_price:
    #     products = products.filter(price__gte=min_price)

    # if max_price:
    #     products = products.filter(price__lte=max_price)
    
    # sort = request.GET.get("sort")

    # if sort == "low":
    #  products = products.order_by("price")

    # elif sort == "high":
    #  products = products.order_by("-price")

    # elif sort == "new":
    #  products = products.order_by("-id")
    
    # paginator = Paginator(products, 6)  # 6/page
    # page_number = request.GET.get('page')
    # products = paginator.get_page(page_number)

    return render(request,
                  "category/products.html",
                  {
                      "products": products,
                      "subcategory": subcategory,
                      "categories": Category.objects.all()
                  })



from .models import Product

def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)

    return render(request, "category/product_detail.html", {
        "product": product
    })

from django.shortcuts import redirect

from django.http import JsonResponse
from .models import Product

from django.http import JsonResponse

def add_to_cart(request, product_id):
    cart = request.session.get('cart', {})
    pid = str(product_id)

    if pid in cart:
        cart[pid] += 1
    else:
        cart[pid] = 1

    request.session['cart'] = cart

    # calculate total cart items
    count = sum(cart.values())

    return JsonResponse({
        "status": "added",
        "cart_count": count
    })


from .models import Product

def cart_view(request):
    cart = request.session.get('cart', {})
    products = []
    total = 0

    for product_id, quantity in cart.items():
        product = Product.objects.get(id=product_id)
        product.quantity = quantity
        product.total_price = quantity * product.price
        total += product.total_price
        products.append(product)

    return render(request, "category/cart.html", {
        "products": products,
        "total": total
    })

def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})

    if str(product_id) in cart:
        del cart[str(product_id)]

    request.session['cart'] = cart

    return redirect('cart')

def update_cart(request, product_id, action):
    cart = request.session.get('cart', {})

    pid = str(product_id)

    if pid in cart:
        if action == "inc":
            cart[pid] += 1
        elif action == "dec":
            cart[pid] -= 1

            if cart[pid] <= 0:
                del cart[pid]

    request.session['cart'] = cart
    return redirect('cart')

from .models import Order

@login_required
def checkout(request):

    cart = request.session.get('cart', {})
    total = 0

    for pid, qty in cart.items():
        product = Product.objects.get(id=pid)
        total += product.price * qty

    if request.method == "POST":
        name = request.POST['name']
        address = request.POST['address']
        phone = request.POST['phone']

        
        order = Order.objects.create(
            user=request.user,
            name=name,
            address=address,
            phone=phone,
            total=total
        )

        for pid, qty in cart.items():
            product = Product.objects.get(id=pid)


        OrderItem.objects.create(
        order=order,
        product=product,
        quantity=qty,
        price=product.price,
    )


        request.session['cart'] = {}

        return redirect('order_success')

    return render(request, "category/checkout.html", {
        "total": total
    })



def cart_count(request):
    cart = request.session.get('cart', {})
    count = sum(cart.values())
    return {'cart_count': count}

def order_success(request):
    return render(request, "category/order_success.html")

from django.contrib.auth.decorators import login_required

@login_required
def my_orders(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, "category/my_orders.html",
                  {"orders": orders})

@login_required
def order_detail(request, order_id):
    order = Order.objects.get(id=order_id, user=request.user)

    items = order.items.all()

    for item in items:
     item.total_price = item.price * item.quantity


    return render(request,
                  "category/order_detail.html",
                  {"order": order,
                   "items": items})

def search_products(request):
    query = request.GET.get("q")

    products = []

    if query:
        products = Product.objects.filter(
            name__icontains=query
        )

    return render(request,
                  "category/search_results.html",
                  {"products": products,
                   "query": query})


@login_required
def add_to_wishlist(request, product_id):
    product = Product.objects.get(id=product_id)

    Wishlist.objects.get_or_create(
        user=request.user,
        product=product
    )

    return redirect(request.META.get('HTTP_REFERER', '/'))

@login_required
def wishlist_view(request):
    items = Wishlist.objects.filter(user=request.user)

    return render(request,
                  "category/wishlist.html",
                  {"items": items})

@login_required
def remove_from_wishlist(request, product_id):
    Wishlist.objects.filter(
        user=request.user,
        product_id=product_id
    ).delete()

    return redirect('wishlist')

@login_required
def add_review(request, product_slug):
    product = Product.objects.get(slug=product_slug)

    if request.method == "POST":
        rating = request.POST['rating']
        comment = request.POST['comment']

        Review.objects.create(
            product=product,
            user=request.user,
            rating=rating,
            comment=comment
        )

    return redirect('product_detail', slug=product_slug)

from django.contrib.auth.models import User
from django.contrib.auth import login
from django.shortcuts import render, redirect

def signup(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = User.objects.create_user(
            username=username,
            password=password
        )

        login(request, user)
        return redirect('home')

    return render(request, "registration/signup.html")

from django.contrib.auth.decorators import login_required
from django.shortcuts import render

@login_required
def profile(request):
    return render(request, "category/profile.html")
