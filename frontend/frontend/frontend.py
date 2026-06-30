import reflex as rx
from .state import State, Product

def navbar() -> rx.Component:
    return rx.flex(
        rx.hstack(
            rx.heading("🥦 GroceryGo", color="green.400", size="8", font_weight="black"),
            rx.spacer(),
            rx.hstack(
                rx.link("Home", on_click=lambda: State.set_page("home"), cursor="pointer", font_weight="medium", color="gray.300"),
                rx.link("Cart", on_click=lambda: State.set_page("cart"), cursor="pointer", font_weight="medium", color="gray.300"),
                rx.link("Checkout", on_click=lambda: State.set_page("checkout"), cursor="pointer", font_weight="medium", color="gray.300"),
                rx.button(
                    rx.hstack(
                        rx.icon(tag="shopping-cart"),
                        rx.text(State.cart_count, color="white"),
                    ),
                    on_click=lambda: State.set_page("cart"),
                    color_scheme="green",
                    variant="solid",
                    border_radius="full",
                    margin_left="1rem",
                ),
            ),
            padding="1rem 2rem",
            border_bottom="2px solid gray.800",
            background="gray.900",
            width="100%",
            align="center",
            justify="between",
        )
    )

def product_card(product: Product) -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.image(src=product.image, width="100%", height="180px", object_fit="cover", border_radius="lg"),
            rx.vstack(
                rx.text(product.name, font_weight="bold", size="5", color="gray.100"),
                rx.text(f"${product.price}", color="green.400", font_weight="bold", size="3"),
                align="start",
                width="100%",
                margin_y="0.5rem",
            ),
            rx.button(
                rx.hstack(
                    rx.icon(tag="plus"),
                    rx.text("Add to Cart"),
                ),
                on_click=lambda: State.add_to_cart(product.id),
                color_scheme="green",
                width="100%",
                border_radius="md",
            ),
            padding="1rem",
            border="1px solid gray.800",
            border_radius="xl",
            background="gray.800",
            box_shadow="md",
            width="100%",
        ),
        width="280px",
    )

def category_chip(category: str) -> rx.Component:
    return rx.button(
        category,
        on_click=lambda: State.set_category(category),
        variant=rx.cond(State.category_filter == category, "solid", "soft"),
        color_scheme=rx.cond(State.category_filter == category, "green", "gray"),
        border_radius="full",
        padding="0.5rem 1.2rem",
        margin_right="0.5rem",
        cursor="pointer",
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
            columns=rx.breakpoints(initial="1", sm="2", md="3", lg="4"),
            spacing="4",
            padding="2rem",
            width="100%",
        ),
        width="100%",
        align="center",
    )

def cart_page() -> rx.Component:
    def cart_item_row(item):
        return rx.flex(
            rx.hstack(
                rx.image(src="https://via.placeholder.com/50", width="50px", height="50px", border_radius="md"),
                rx.vstack(
                    rx.text("Product Name", font_weight="medium", color="gray.100"),
                    rx.text("Price", color="gray.400"),
                ),
                rx.hstack(
                    rx.button("-", on_click=lambda: State.update_qty(item["id"], -1), size="1"),
                    rx.text(item["qty"], font_weight="bold", color="white"),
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
                border_bottom="1px solid gray.800",
            ),
            width="100%",
            background="gray.800",
        )

    return rx.vstack(
        rx.heading("Your Shopping Cart", size="8", margin_bottom="2rem", color="green.400"),
        rx.cond(
            State.cart,
            rx.flex(
                rx.vstack(
                    rx.foreach(State.cart, cart_item_row),
                    width="60%",
                    border="1px solid gray.800",
                    border_radius="xl",
                    overflow="hidden",
                ),
                rx.vstack(
                    rx.box(
                        rx.vstack(
                            rx.hstack(
                                rx.text("Total", font_weight="medium", color="gray.300"),
                                rx.text(f"${State.cart_total}", font_weight="bold", size="5", color="white"),
                                justify="between",
                                width="100%",
                            ),
                            padding="1rem",
                            background="green.900",
                            border_radius="md",
                            border="1px solid green.700",
                        ),
                        rx.button(
                            "Proceed to Checkout",
                            on_click=lambda: State.set_page("checkout"),
                            color_scheme="green",
                            width="100%",
                            margin_top="1rem",
                            size="3",
                        ),
                        width="40%",
                        padding="2rem",
                        border="1px solid gray.800",
                        border_radius="xl",
                        background="gray.800",
                        box_shadow="md",
                    ),
                    align="start",
                ),
                width="100%",
                gap="2rem",
            ),
            rx.center(
                rx.vstack(
                    rx.icon(tag="shopping-cart", size=40, color="gray.600"),
                    rx.text("Your cart is empty! 🛒", color="gray.500", size="4"),
                    padding="5rem",
                    align="center",
                ),
            ),
        ),
        width="100%",
        padding="2rem",
        align="center",
    )

def checkout_page() -> rx.Component:
    return rx.vstack(
        rx.heading("Checkout", size="8", margin_bottom="2rem", color="green.400"),
        rx.flex(
            rx.vstack(
                rx.text("Delivery Details", font_weight="bold", size="4", margin_bottom="1rem", color="gray.100"),
                rx.vstack(
                    rx.input(placeholder="Full Name", width="100%", background="gray.700", color="white"),
                    rx.input(placeholder="Phone Number", width="100%", background="gray.700", color="white"),
                    rx.text_area(placeholder="Delivery Address", width="100%", background="gray.700", color="white"),
                    rx.input(placeholder="Coupon Code", width="100%", background="gray.700", color="white"),
                    gap="3",
                ),
                padding="2rem",
                border="1px solid gray.800",
                border_radius="xl",
                background="gray.800",
                width="50%",
                box_shadow="sm",
            ),
            rx.vstack(
                rx.text("Order Summary", font_weight="bold", size="4", margin_bottom="1rem", color="gray.100"),
                rx.vstack(
                    rx.hstack(
                        rx.text("Subtotal", color="gray.400"),
                        rx.text(f"${State.cart_total}", color="white"),
                        justify="between",
                        width="100%",
                    ),
                    rx.hstack(
                        rx.text("Delivery Fee", color="gray.400"),
                        rx.text("$2.00", color="white"),
                        justify="between",
                        width="100%",
                    ),
                    rx.divider(color="gray.700"),
                    rx.hstack(
                        rx.text("Total Amount", font_weight="bold", color="gray.100"),
                        rx.text(f"${State.cart_total + 2.00}", font_weight="bold", size="4", color="green.400"),
                        justify="between",
                        width="100%",
                    ),
                    gap="2",
                ),
                rx.button(
                    "Place Order",
                    color_scheme="green",
                    width="100%",
                    margin_top="2rem",
                    size="4",
                ),
                padding="2rem",
                border="1px solid gray.800",
                border_radius="xl",
                background="gray.800",
                width="40%",
                box_shadow="md",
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
        background="gray.950",
        min_height="100vh",
    )

app = rx.App()
app.add_page(index)
