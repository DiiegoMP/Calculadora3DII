"""
Calculadora 3DII

Diego Miguel Picazo
Diciembre 2026
"""

from utils import crear_menu, leer_float, leer_int, leer_cadena
from funciones import calcular_costes
from classes import creality_cr10, anet_a8, pla, abs_filamento, petg, asa, tpu
import time

def main():
    #Función main que mostrará un menú de opciones

    opciones_menu = [
        "Calcular costes",
        "Ver Impresoras",
        "Salir",
    ]

    print ("\n¡Bienvenido a la Calculadora 3DII!")
    time.sleep(1)

    while True:

        opcion = crear_menu(opciones_menu)

        # OPCION 1 - Calcular costes
        if opcion == 1:

            calcular_costes ()

        # OPCION 2 - Ver Impresoras
        elif opcion == 2:
            pass

        # OPCION 3 - Salir del programa
        elif opcion == 3:
            print ("Saliendo del programa...")
            break


if __name__ == "__main__":
    main()
