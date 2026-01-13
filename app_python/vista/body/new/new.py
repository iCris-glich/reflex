import reflex as rx
from app_python.data.product import Productos

class State(rx.State):
    lista_productos: list[Productos] = []

    def cargar_productos(self):
        with rx.session() as session:
            self.lista_productos = session.exec(Productos.select()).all()
    
    def producto_prueba(self):
        with rx.session() as session:
            # Añadimos 'categoria' porque es obligatoria en tu modelo
            p1 = Productos(nombre="Television LG", img="https://backoffice.max.com.gt/media/catalog/product/d/z/dz-01.png", precio=8000, stock=45, categoria="Electrónica")
            p2 = Productos(nombre="Honor X6B", img="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSiW9N9_89T-N1LCMTH_AHwiKlfFIdTmzhHTw&s", precio=4500, stock=15, categoria="Celulares")
            
            # PASO VITAL: Añadir y confirmar
            session.add(p1)
            session.add(p2)
            session.commit()
        
        # Después de guardar, recargamos la lista automáticamente
        return State.cargar_productos

def new() -> rx.Component:
    return rx.grid(
        rx.foreach(
            State.lista_productos,
            lambda item: rx.box(
                rx.image(
                    src=item.img,
                    width="100%", 
                    height="250px",
                    object_fit="contain",
                ),
                rx.text(item.nombre, font_size="15px"),
                rx.text(
                    f"${item.precio}", 
                    font_weight="bold", # <--- Corregido 'weight'
                ),
                padding="1em", 
                border_radius="12px", 
                box_shadow="lg",
                _hover={
                    "transform": "scale(1.05)", # <--- Corregido 'transform'
                    "transition": "0.3s"
                },
            )
        ),
       
        columns=rx.breakpoints(
            initial="1",
            sm="2", 
            md="3",
            lg="4",
        ),
        spacing="6",
        width="100%", 
        on_mount=State.cargar_productos
    )