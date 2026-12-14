"""
Calculadora3DII

Diego Miguel Picazo
"""

from utils import crear_menu, leer_float, leer_int
from funciones import calculo_costes


def main():
    #Función main que pedirá introducir la cantidad de horas y el uso de filamentos estimado por el slicer

    opciones_menu = [
        "Calcular costes",
        "Salir",
    ]

    while True:

        opcion = crear_menu(opciones_menu)

        # OPCION 1 - Calcular costes
        if opcion == 1:
            horas_slicer = leer_float("Introduzca el número de horas en imprimir estimadas por el slicer: ")
            gramos_slicer = leer_int("Introduzca los gramos consumidos estimados por el slicer: ")
            horas_mano_de_obra = leer_float("Introduzca las horas de mano de obra estimadas: ")

        # OPCION 2 - Salir del programa
        elif opcion == 2:
            print ("Saliendo del programa...")
            break


if __name__ == "__main__":
    main()