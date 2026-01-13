import reflex as rx
from app_python.componentes.barraNavegacion import BarraNavegacion
from app_python.vista.links.links import links
from app_python.vista.body.new import new

class State(rx.State):
   pass

def index() -> rx.Component:
    return rx.box(
        rx.vstack(
                BarraNavegacion(),
                rx.center(
                    new.new(),
                    margin_left="100px"
            ),
            spacing="5",
        ),
        padding="16px"
    )

app = rx.App()
app.add_page(index)
