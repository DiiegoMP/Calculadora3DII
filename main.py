"""
Calculadora 3DII

Diego Miguel Picazo
Diciembre 2026
"""

from utils import crear_menu, leer_float, leer_int
from funciones import calculo_costes
from classes import Impresora3D
import time


CrealityCR10 = Impresora3D("Creality", "CR10 v3", 430)
AnetA8 = Impresora3D ("Anet", "A8", 150)

def setup ():
    """
    Con esta función estableceremos las variables necesarias para el funcionamiento del programa.
    Estas función es temporal hasta que se puedan crear, almacenar y guardar de manera permanente las variables.
    """
    pass


def main():
    #Función main que pedirá introducir la cantidad de horas y el uso de filamentos estimado por el slicer

    opciones_menu = [
        "Calcular costes",
        "Ver Impresoras",
        "Salir",
    ]
    print ("\n¡Bienvenido a la Calculadora 3DII!")
    time.sleep(1)

    setup()
    while True:

        opcion = crear_menu(opciones_menu)

        # OPCION 1 - Calcular costes
        if opcion == 1:
            horas_slicer = leer_float("Introduzca el número de horas en imprimir estimadas por el slicer: ")
            gramos_slicer = leer_int("Introduzca los gramos consumidos estimados por el slicer: ")
            horas_mano_de_obra = leer_float("Introduzca las horas de mano de obra estimadas: ")

        # OPCION 2 - Ver Impresoras
        elif opcion == 2:
            pass

        # OPCION 3 - Salir del programa
        elif opcion == 3:
            print ("Saliendo del programa...")
            break


if __name__ == "__main__":
    main()
