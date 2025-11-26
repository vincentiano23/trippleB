class Cart:
    def __init__(self, request):
        self.session = request.session
        cart = self.session.get("cart")

        if not cart:
            cart = self.session["cart"] = {}

        self.cart = cart

    def add(self, product, quantity=1):
        product_id = str(product.id)

        if product_id not in self.cart:
            self.cart[product_id] = {"quantity": quantity, "price": str(product.price)}
        else:
            self.cart[product_id]["quantity"] += quantity

        self.session.modified = True

    def remove(self, product_id):
        if str(product_id) in self.cart:
            del self.cart[str(product_id)]
            self.session.modified = True

    def clear(self):
        self.session["cart"] = {}
        self.session.modified = True

    def get_items(self):
        return self.cart
