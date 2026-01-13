import reflex as rx

def icono(icono, articulo="deberías comprar") -> rx.Component:
    return rx.box(
        rx.link(
            rx.icon(icono, color="white", size=50)
        ),
        rx.vstack(
            rx.text(articulo, color="white"),
            bg="#1a1a1a",
            font_size="16px",
            box_shadow="xl",
            padding="8px",
            border_radius="14px",
            position="absolute",
            min_width="200px",
            right="15px",
            opacity="0",
            transform="translateY(-10px)",
            transition="all 0.25s ease",
            z_index="1000",
            class_name="tooltip",
        ),
        position="relative",
        _hover={
            "&:hover .tooltip": {
                "opacity": "1",
                "transform": "translateY(0)",
            }
        }
    )
