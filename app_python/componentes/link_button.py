import reflex as rx 

def linkButton (texto: str, url: str) -> rx.Component:
    return rx.link(
        rx.button(
            texto,
            variant = "classic", 
            border_radius = "50px"     
        ),
        href=url,
        is_external=True
    )