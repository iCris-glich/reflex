import reflex as rx
from app_python.componentes.dropmenu import dropmenu

def BarraNavegacion() -> rx.Component:
    return rx.hstack(
        rx.link(
            rx.avatar(
                src="/images.png",
                size="8"
            ),
            hrfe = "https://inumbiasport.com/",
        ),
        dropmenu(
            "Caballero"
        ),
        dropmenu(
            "Dama"
        ),
        position="sticky",
        top = "0",
        bg = "black",
        padding = "16px",
        z_index = "999",
    )