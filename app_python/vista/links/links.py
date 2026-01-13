import reflex as rx
from app_python.componentes.link_button import linkButton

def links() -> rx.Component:
    return rx.vstack(
        linkButton(texto="Enlace", url= "https://www.youtube.com/watch?v=GoLJJRIWCLU&list=RDGoLJJRIWCLU&start_radio=1"),
        linkButton(texto="Twitch", url= "https://www.youtube.com/watch?v=GoLJJRIWCLU&list=RDGoLJJRIWCLU&start_radio=1"),
        linkButton(texto="Instagram", url= "https://www.youtube.com/watch?v=GoLJJRIWCLU&list=RDGoLJJRIWCLU&start_radio=1"),
        linkButton(texto="YouTube", url= "https://www.youtube.com/watch?v=GoLJJRIWCLU&list=RDGoLJJRIWCLU&start_radio=1"),
        linkButton(texto="Facebook", url= "https://www.youtube.com/watch?v=GoLJJRIWCLU&list=RDGoLJJRIWCLU&start_radio=1"),
    )