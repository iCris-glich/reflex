import reflex as rx

def dropmenu(titulo: str) -> rx.Component:
    return rx.box(
        rx.button(
            titulo, 
            bg="black",
            color="white", 
            font_size="20px"
        ),
        rx.vstack(
            rx.link("Running", color="black"),
            rx.text("Training"),
            rx.text("Futbol"),
            rx.text("Baloncesto"),
            bg="white",
            font_size="20px",
            box_shadow="md",
            padding="8px",
            position="absolute",
            top="100%",
            left="0",
            display="none",
            z_index="1000"
        ),
        position="relative",
        cursor="pointer",
        _hover={
            "&:hover > div" : {
                "display" : "flex"
            }
        }
    )