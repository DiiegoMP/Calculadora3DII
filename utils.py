"""
==========================
        utils.py
==========================
"""

def crear_menu(opciones_menu: list, texto_cabezera: str = "--- MENÚ DE OPCIONES ---") -> int:
    """
    Muestra un menú de opciones y devuelve la opción seleccionada por el usuario.
    """

    while True:
        print(f"\n{texto_cabezera}")
        for i, opcion in enumerate(opciones_menu, start=1):
            print(f"{i}. {opcion}")

        entrada = leer_int("\nSeleccione una opción válida: ")
        if 1 <= entrada <= len(opciones_menu):
            return entrada
        print("Opción fuera de rango. Inténtelo de nuevo.")

        
def leer_cadena(mensaje: str = "Introduce un texto: ") -> str:
    """
    Solicita una cadena de texto por teclado y valida que no esté vacía.

    Args:
        mensaje (str): Mensaje a mostrar al usuario.

    Returns:
        str: La cadena de texto introducida.
    """

    while True:
        entrada = input(mensaje).strip()
        if entrada:
            return entrada
        print("Error: El texto no puede estar vacío. Por favor, intente de nuevo.")


def leer_float(mensaje: str = "Introduce un número decimal: ") -> float:
    """
    Lee un número decimal del teclado con validación.
    """

    while True:
        opcion = input(f"{mensaje}")
        try:
            return float(opcion)
        except ValueError:
            print("Entrada no válida. Por favor, introduce un número decimal.")


def leer_int(mensaje: str = "Introduce un número entero: ") -> int:
    """
    Lee un número entero del teclado con validación.
    """

    while True:
        opcion = input(f"{mensaje}")
        try:
            return int(opcion)
        except ValueError:
            print("Entrada no válida.")
