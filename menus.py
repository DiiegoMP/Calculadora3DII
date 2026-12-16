"""
===============
    MENUS.PY
===============

Archivo encargado de gestionar los submenus del menú principal.
"""

from data import impresoras, filamentos
#from funciones import agregar_impresora
from utils import crear_menu, leer_cadena, leer_float, leer_int


def submenu_gestion_impresoras():
    """
    Función encargada de mostrar el submenú de gestión de las impresoras
    """
    menu = [
        "Ver impresoras",
        "Añadir impresora",
        "Modificar impresora",
        "Eliminar impresora",
        "Volver al menú principal"
    ]

    opcion = crear_menu(menu, "--- Gestión de impresoras ---")

    #OPCIÓN 1 - Ver impresoras
    if opcion == 1:
        pass
    
    #OPCIÓN 5 - Volver al menú principal
    elif opcion == 5:
        break

def submenu_gestion_filamentos():
    pass