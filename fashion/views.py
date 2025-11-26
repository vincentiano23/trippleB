from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import UserCreationForm
from .models import Product, Category
from .cart import Cart


def home(request):
    categories = Category.objects.all()
    products = Product.objects.all()
    return render(request, "fashion/home.html", {
        "categories": categories,
        "products": products
    })


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    return render(request, "fashion/product_detail.html", {"product": product})


def category_products(request, slug):
    category = get_object_or_404(Category, slug=slug)
    return render(request, "fashion/category.html", {
        "category": category,
        "products": category.products.all()
    })


# CART
def add_to_cart(request, id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=id)
    cart.add(product)
    return redirect("cart")


def cart_view(request):
    cart = Cart(request).get_items()
    products = []
    total_cost = 0

    for product_id, item in cart.items():
        product = Product.objects.get(id=product_id)
        subtotal = product.price * item["quantity"]
        total_cost += subtotal

        products.append({
            "product": product,
            "quantity": item["quantity"],
            "total": subtotal
        })

    return render(request, "fashion/cart.html", {
        "items": products,
        "cart_total": total_cost
    })


def checkout(request):
    return render(request, "fashion/checkout.html")


# AUTH
def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = UserCreationForm()
    return render(request, "fashion/register.html", {"form": form})
