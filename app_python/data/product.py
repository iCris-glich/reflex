import reflex as rx

class Productos(rx.Model, table=True):
    """Esquenma para usar una base de datos"""
    nombre: str
    img: str
    precio: float
    categoria: str
    stock: int