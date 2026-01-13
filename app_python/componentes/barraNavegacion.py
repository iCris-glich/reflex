import reflex as rx
from app_python.componentes.dropmenu import dropmenu
from app_python.componentes.icono import icono

def BarraNavegacion() -> rx.Component:
    return rx.hstack(
        rx.link(
            rx.avatar(
                src="/image.png",
                size="8"
            ),
        ),
        
        rx.hstack(
            dropmenu("Categoría", ["Telefonos", "Television"]),
            spacing="6",
            display=["none", "flex"]
        ),

        rx.spacer(),
        icono(
            "shopping_bag"
        ),
        position="sticky",
        top = "0",
        bg = "#8B98AC",
        width="100%",
        border_radius="12px",
        padding = "16px",
        z_index = "999",
    )