import reflex as rx

items = [
    {
        "titulo": "Converse All Star Hi Top Chuck",
        "img": "https://m.media-amazon.com/images/I/81B6cagYeRL._AC_SL400_.jpg"
    },
    {
        "titulo": "Converse All Star Hi Top Chuck",
        "img": "https://m.media-amazon.com/images/I/81B6cagYeRL._AC_SL400_.jpg"
    },
    {
        "titulo": "Converse All Star Hi Top Chuck",
        "img": "https://m.media-amazon.com/images/I/81B6cagYeRL._AC_SL400_.jpg"
    },
    {
        "titulo": "Converse All Star Hi Top Chuck",
        "img": "https://m.media-amazon.com/images/I/81B6cagYeRL._AC_SL400_.jpg"
    },
    {
        "titulo": "Converse All Star Hi Top Chuck",
        "img": "https://m.media-amazon.com/images/I/81B6cagYeRL._AC_SL400_.jpg"
    },
    {
        "titulo": "Converse All Star Hi Top Chuck",
        "img": "https://m.media-amazon.com/images/I/81B6cagYeRL._AC_SL400_.jpg"
    },
    {
        "titulo": "Converse All Star Hi Top Chuck",
        "img": "https://m.media-amazon.com/images/I/81B6cagYeRL._AC_SL400_.jpg"
    },
    {
        "titulo": "Converse All Star Hi Top Chuck",
        "img": "https://m.media-amazon.com/images/I/81B6cagYeRL._AC_SL400_.jpg"
    },
    {
        "titulo": "Converse All Star Hi Top Chuck",
        "img": "https://m.media-amazon.com/images/I/81B6cagYeRL._AC_SL400_.jpg"
    },
]

def new() -> rx.Component:
    return rx.grid(
        *[
            rx.box(
                rx.image(
                    src=item["img"],
                    width="350px",
                    height="350px",
                    object_fit="contain",
                ),
                rx.text(item["titulo"], font_size="15px"),
                padding="1em",
                border_radius="12px",
                box_shadow="lg",
                _hover = {
                    "transform" : "scale(1.20)",
                    "transition" : "5.0"
                }
            )
            for item in items
        ],
        columns="4",
        min_child_width="200px",
        spacing="6",
        width = "100%",
    )
