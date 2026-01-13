import reflex as rx

def dropmenu(titulo: str, categoria: list[str]) -> rx.Component:
    return rx.box(
        rx.button(
            titulo,
            bg="#111111",
            color="white",
            font_size="18px",
            border_radius="8px",
            _hover={"bg": "#222222"},
            
        ),
        rx.vstack(
            rx.foreach(
                categoria,
                lambda categoria: rx.link(
                    categoria,
                    href="#",
                    color="white",
                    padding="10px 14px",
                    border_radius="8px",
                    width="100%",
                    _hover={
                        "bg": "#2a2a2a",
                        "color": "#4da3ff"
                    }
                )
            ),
            bg="#1a1a1a",
            font_size="16px",
            box_shadow="xl",
            padding="8px",
            border_radius="14px",
            position="absolute",
            top="110%",
            left="0",
            min_width="200px",
            opacity="0",
            transform="translateY(-10px)",
            transition="all 0.25s ease",
            z_index="1000"
        ),
        position="relative",
        cursor="pointer",
        _hover={
            "&:hover > div": {
                "opacity": "1",
                "transform": "translateY(0)"
            }
        }
    )
