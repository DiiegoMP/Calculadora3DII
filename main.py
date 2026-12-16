"""
Calculadora 3DII

Diego Miguel Picazo
Diciembre 2026
test
"""

from utils import crear_menu
from funciones import calcular_costes
#from classes import creality_cr10, anet_a8, pla, abs_filamento, petg, asa, tpu
import time

def main():
    #Función main que mostrará un menú de opciones

    opciones_menu = [
        "Calcular costes",
        "Ver Impresoras",
        "Salir",
    ]
    print ("\n" * 100)
    print ("\n¡Bienvenido a la Calculadora 3DII!")

    while True:

        opcion = crear_menu(opciones_menu)

        # OPCION 1 - Calcular costes
        if opcion == 1:

            calcular_costes ()

            input ("Pulse intro para continuar...")

        # OPCION 2 - Ver Impresoras
        elif opcion == 2:
            pass

        # OPCION 3 - Salir del programa
        elif opcion == 3:
            print ("Saliendo del programa...")
            break
        
        time.sleep (1)

if __name__ == "__main__":
    main()
