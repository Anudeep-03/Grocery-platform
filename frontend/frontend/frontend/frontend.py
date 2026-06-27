import reflex as rx
from .state import State, Product

def navbar() -> rx.Component:
    return rx.flex(
        rx.hstack(
            rx.heading("🥦 GroceryGo", color="emerald-600", size="7"),
            rx.spacer(),
            rx.hstack(
                rx.link("Home", on_click=lambda: State.set_page("home"), cursor="pointer", font_weight="medium"),
                rx.link("Cart", on_click=lambda: State.set_page("cart"), cursor="pointer", font_weight="medium"),
                rx.link("Checkout", on_click=lambda: State.set_page("checkout"), cursor="pointer", font_weight="medium"),
                rx.button(
                    rx.hstack(
                        rx.icon(tag="shopping-cart"),
                        rx.text(State.cart_count, color="white"),
                    ),
                    on_click=lambda: State.set_page("cart"),
                    color_scheme="emerald",
                    variant="soft",
                    border_radius="full",
                ),
            ),
            padding="1rem",
            border_bottom="1px solid #eee",
            width="100%",
            align="center",
            justify="between",
        )
    )

def product_card(product: Product) -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.image(src=product.image, width="100%", height="150px", object_fit="cover", border_radius="lg"),
            rx.text(product.name, font_weight="bold", size="4"),
            rx.text(f"${product.price}", color="gray.600"),
            rx.button(
                "Add to Cart",
                on_click=lambda: State.add_to_cart(product.id),
                color_scheme="emerald",
                width="100%",
            ),
            padding="1rem",
            border="1px solid #eee",
            border_radius="lg",
            background="white",
            box_shadow="sm",
            width="100%",
        ),
        width="300px",
    )

def category_chip(category: str) -> rx.Component:
    return rx.button(
        category,
        on_click=lambda: State.set_category(category),
        variant="soft",
        color_scheme="emerald" if State.category_filter == category else "gray",
        border_radius="full",
        padding="0.5rem 1rem",
        margin_right="0.5rem",
    )

def home_page() -> rx.Component:
    categories = ["All", "Fruits", "Vegetables", "Dairy", "Snacks", "Beverages", "Household"]
    return rx.vstack(
        rx.hstack(
            [category_chip(cat) for cat in categories],
            overflow_x="auto",
            padding="1rem",
            justify="center",
            width="100%",
        ),
        rx.grid(
            rx.foreach(State.filtered_products, product_card),
            columns=[1, 2, 3, 4],
            spacing="4",
            padding="2rem",
            width="100%",
        ),
        width="100%",
        align="center",
    )

def cart_page() -> rx.Component:
    def cart_item_row(item):
        # We need to find the product details from the product list
        # In Reflex, it's easier to handle this via a state helper
        return rx.flex(
            rx.hstack(
                rx.image(src="https://via.placeholder.com/50", width="50px", height="50px", border_radius="md"),
                rx.vstack(
                    rx.text("Product Name", font_weight="medium"), # Simplified for mock
                    rx.text("Price", color="gray.500"),
                ),
                rx.hstack(
                    rx.button("-", on_click=lambda: State.update_qty(item["id"], -1), size="1"),
                    rx.text(item["qty"]),
                    rx.button("+", on_click=lambda: State.update_qty(item["id"], 1), size="1"),
                ),
                rx.button(
                    rx.icon(tag="trash-2"),
                    on_click=lambda: State.remove_from_cart(item["id"]),
                    color_scheme="red",
                    variant="ghost",
                ),
                width="100%",
                justify="between",
                align="center",
                padding="1rem",
                border_bottom="1px solid #eee",
            ),
            width="100%",
        )

    return rx.vstack(
        rx.heading("Your Shopping Cart", size="7", margin_bottom="1rem"),
        rx.cond(
            State.cart,
            rx.flex(
                rx.vstack(
                    rx.foreach(State.cart, cart_item_row),
                    width="60%",
                ),
                rx.vstack(
                    rx.box(
                        rx.vstack(
                            rx.hstack(
                                rx.text("Total"),
                                rx.text(f"${State.cart_total}", font_weight="bold"),
                                justify="between",
                                width="100%",
                            ),
                            padding="1rem",
                            background="gray.50",
                            border_radius="md",
                        ),
                        rx.button(
                            "Proceed to Checkout",
                            on_click=lambda: State.set_page("checkout"),
                            color_scheme="emerald",
                            width="100%",
                            margin_top="1rem",
                        ),
                        width="40%",
                        padding="2rem",
                        border="1px solid #eee",
                        border_radius="lg",
                    ),
                    align="start",
                ),
                width="100%",
                gap="2rem",
            ),
            rx.center(
                rx.text("Your cart is empty! 🛒"),
                padding="5rem",
            ),
        ),
        width="100%",
        padding="2rem",
        align="center",
    )

def checkout_page() -> rx.Component:
    return rx.vstack(
        rx.heading("Checkout", size="7", margin_bottom="1rem"),
        rx.flex(
            rx.vstack(
                rx.text("Delivery Details", font_weight="bold", size="4"),
                rx.input(placeholder="Full Name", width="100%"),
                rx.input(placeholder="Phone Number", width="100%"),
                rx.text_area(placeholder="Delivery Address", width="100%"),
                rx.input(placeholder="Coupon Code", width="100%"),
                gap="3",
                padding="2rem",
                border="1px solid #eee",
                border_radius="lg",
                width="50%",
            ),
            rx.vstack(
                rx.text("Order Summary", font_weight="bold", size="4"),
                rx.hstack(
                    rx.text("Subtotal"),
                    rx.text(f"${State.cart_total}"),
                    justify="between",
                    width="100%",
                ),
                rx.hstack(
                    rx.text("Delivery Fee"),
                    rx.text("$2.00"),
                    justify="between",
                    width="100%",
                ),
                rx.divider(),
                rx.hstack(
                    rx.text("Total Amount", font_weight="bold"),
                    rx.text(f"${State.cart_total + 2.00}", font_weight="bold"),
                    justify="between",
                    width="100%",
                ),
                rx.button(
                    "Place Order",
                    color_scheme="emerald",
                    width="100%",
                    margin_top="2rem",
                    size="4",
                ),
                padding="2rem",
                border="1px solid #eee",
                border_radius="lg",
                width="40%",
            ),
            width="100%",
            justify="center",
            gap="2rem",
        ),
        width="100%",
        padding="2rem",
        align="center",
    )

def index() -> rx.Component:
    return rx.box(
        navbar(),
        rx.cond(
            State.page == "home",
            home_page(),
            rx.cond(
                State.page == "cart",
                cart_page(),
                checkout_page(),
            ),
        ),
        background="white",
        min_height="100vh",
    )

app = rx.App()
app.add_page(index)
