"""
==========================
    ARCHIVO utils.py
==========================
"""

def leer_int(mensaje: str = "Introduce un número entero: ") -> int:
    """
    Lee un número entero del teclado con validación.
    """

    if not mensaje:
        mensaje = "Introduce un número entero: "

    while True:
        opcion = input(f"{mensaje}")
        try:
            return int(opcion)
        except ValueError:
            print("Entrada no válida. Por favor, introduce un número entero.")

def leer_float(mensaje: str = "Introduce un número decimal: ") -> float:
    """
    Lee un número decimal del teclado con validación.
    """

    if not mensaje:
        mensaje = "Introduce un número decimal: "

    while True:
        opcion = input(f"{mensaje}")
        try:
            return float(opcion)
        except ValueError:
            print("Entrada no válida. Por favor, introduce un número decimal.")


def crear_menu(opciones_menu: list) -> int:
    """
    Muestra un menú de opciones y devuelve la opción seleccionada por el usuario.
    """

    while True:
        print("\n--- MENÚ DE OPCIONES ---")
        for i, opcion in enumerate(opciones_menu, start=1):
            print(f"{i}. {opcion}")

        entrada = leer_int("\nSeleccione una opción válida: ")
        if 1 <= entrada <= len(opciones_menu):
            return entrada
        print("Opción fuera de rango. Inténtelo de nuevo.")