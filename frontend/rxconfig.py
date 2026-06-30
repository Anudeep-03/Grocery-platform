import reflex as rx

config = rx.Config(
    app_name="frontend",
    frontend_host="0.0.0.0",
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
    ]
)