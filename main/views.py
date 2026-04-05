from django.shortcuts import get_object_or_404, redirect, render
from .models import Product


def get_cart(request):
    return request.session.get("cart", {})


def save_cart(request, cart):
    request.session["cart"] = cart
    request.session.modified = True


def build_cart_items(request):
    cart = get_cart(request)
    product_ids = [int(product_id) for product_id in cart.keys()]
    products = Product.objects.in_bulk(product_ids)

    items = []

    for product_id, qty in cart.items():
        product = products.get(int(product_id))
        if not product:
            continue

        items.append({
            "product": product,
            "qty": qty,
            "line_total": product.price * qty,
        })

    return items


def get_cart_count(request):
    return sum(get_cart(request).values())


def home(request):
    popular_products = Product.objects.all()[:4]
    categories = sorted(Product.objects.order_by().values_list("category", flat=True).distinct())

    context = {
        "products": popular_products,
        "categories": categories,
        "cart_count": get_cart_count(request),
    }
    return render(request, "shop/home.html", context)


def catalog(request):
    query = request.GET.get("q", "").strip()
    category = request.GET.get("category", "").strip()

    filtered_products = Product.objects.all()

    if query:
        filtered_products = filtered_products.filter(name__icontains=query)

    if category:
        filtered_products = filtered_products.filter(category=category)

    categories = sorted(Product.objects.order_by().values_list("category", flat=True).distinct())

    context = {
        "products": filtered_products,
        "categories": categories,
        "selected_category": category,
        "query": query,
        "cart_count": get_cart_count(request),
    }
    return render(request, "shop/catalog.html", context)


def product_detail(request, product_id):
    product = get_object_or_404(Product, pk=product_id)
    related_products = Product.objects.filter(category=product.category).exclude(pk=product.pk)[:4]

    context = {
        "product": product,
        "related_products": related_products,
        "cart_count": get_cart_count(request),
    }
    return render(request, "shop/product_detail.html", context)


def cart(request):
    cart_items = build_cart_items(request)
    total_price = sum(item["line_total"] for item in cart_items)
    cart_count = sum(item["qty"] for item in cart_items)

    context = {
        "cart_items": cart_items,
        "total_price": total_price,
        "cart_count": cart_count,
    }
    return render(request, "shop/cart.html", context)


def add_to_cart(request, product_id):
    if request.method == "POST":
        product = get_object_or_404(Product, pk=product_id, in_stock=True)
        cart = get_cart(request)

        product_id = str(product.id)
        cart[product_id] = cart.get(product_id, 0) + 1

        save_cart(request, cart)

    return redirect("cart")


def change_cart_qty(request, product_id, action):
    if request.method == "POST":
        cart = get_cart(request)
        product_id = str(product_id)

        if product_id in cart:
            if action == "plus":
                cart[product_id] += 1
            elif action == "minus":
                cart[product_id] -= 1
                if cart[product_id] <= 0:
                    del cart[product_id]

            save_cart(request, cart)

    return redirect("cart")


def remove_from_cart(request, product_id):
    if request.method == "POST":
        cart = get_cart(request)
        product_id = str(product_id)

        if product_id in cart:
            del cart[product_id]
            save_cart(request, cart)

    return redirect("cart")