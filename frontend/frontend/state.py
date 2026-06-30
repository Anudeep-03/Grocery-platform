import reflex as rx
from typing import List, Dict
from dataclasses import dataclass

# Product Model
@dataclass
class Product:
    id: str
    name: str
    category: str
    price: float
    image: str

# Mock Data
MOCK_PRODUCTS = [
    # Fruits
    Product(id="f1", name="Organic Bananas", category="Fruits", price=0.99, image="https://via.placeholder.com/150?text=Bananas"),
    Product(id="f2", name="Red Apples", category="Fruits", price=2.49, image="https://via.placeholder.com/150?text=Apples"),
    Product(id="f3", name="Fresh Mangoes", category="Fruits", price=3.99, image="https://via.placeholder.com/150?text=Mangoes"),
    # Vegetables
    Product(id="v1", name="Carrots", category="Vegetables", price=1.29, image="https://via.placeholder.com/150?text=Carrots"),
    Product(id="v2", name="Broccoli", category="Vegetables", price=1.99, image="https://via.placeholder.com/150?text=Broccoli"),
    Product(id="v3", name="Spinach", category="Vegetables", price=2.50, image="https://via.placeholder.com/150?text=Spinach"),
    # Dairy
    Product(id="d1", name="Whole Milk", category="Dairy", price=3.49, image="https://via.placeholder.com/150?text=Milk"),
    Product(id="d2", name="Greek Yogurt", category="Dairy", price=1.50, image="https://via.placeholder.com/150?text=Yogurt"),
    Product(id="d3", name="Cheddar Cheese", category="Dairy", price=4.99, image="https://via.placeholder.com/150?text=Cheese"),
    # Snacks
    Product(id="s1", name="Potato Chips", category="Snacks", price=2.99, image="https://via.placeholder.com/150?text=Chips"),
    Product(id="s2", name="Mixed Nuts", category="Snacks", price=5.49, image="https://via.placeholder.com/150?text=Nuts"),
    Product(id="s3", name="Dark Chocolate", category="Snacks", price=3.20, image="https://via.placeholder.com/150?text=Chocolate"),
    # Beverages
    Product(id="b1", name="Orange Juice", category="Beverages", price=4.20, image="https://via.placeholder.com/150?text=Juice"),
    Product(id="b2", name="Sparkling Water", category="Beverages", price=1.80, image="https://via.placeholder.com/150?text=Water"),
    Product(id="b3", name="Coffee Beans", category="Beverages", price=12.99, image="https://via.placeholder.com/150?text=Coffee"),
    # Household
    Product(id="h1", name="Paper Towels", category="Household", price=2.10, image="https://via.placeholder.com/150?text=Towels"),
    Product(id="h2", name="Dish Soap", category="Household", price=3.50, image="https://via.placeholder.com/150?text=Soap"),
    Product(id="h3", name="Laundry Detergent", category="Household", price=14.99, image="https://via.placeholder.com/150?text=Detergent"),
]

class State(rx.State):
    # App State
    products: List[Product] = MOCK_PRODUCTS
    cart: List[Dict] = [] # List of {id: str, qty: int}
    category_filter: str = "All"
    page: str = "home"

    def set_page(self, page_name: str):
        self.page = page_name

    def set_category(self, category: str):
        self.category_filter = category

    def add_to_cart(self, product_id: str):
        # Check if already in cart
        for item in self.cart:
            if item["id"] == product_id:
                item["qty"] += 1
                return
        # New item
        self.cart.append({"id": product_id, "qty": 1})

    def remove_from_cart(self, product_id: str):
        self.cart = [item for item in self.cart if item["id"] != product_id]

    def update_qty(self, product_id: str, delta: int):
        for item in self.cart:
            if item["id"] == product_id:
                item["qty"] = max(1, item["qty"] + delta)
                break

    @rx.var
    def cart_count(self) -> int:
        return sum(item["qty"] for item in self.cart)

    @rx.var
    def cart_total(self) -> float:
        total = 0.0
        for item in self.cart:
            # Find product price
            prod = next((p for p in self.products if p.id == item["id"]), None)
            if prod:
                total += prod.price * item["qty"]
        return round(total, 2)

    @rx.var
    def filtered_products(self) -> List[Product]:
        if self.category_filter == "All":
            return self.products
        return [p for p in self.products if p.category == self.category_filter]
