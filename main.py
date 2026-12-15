"""
Calculadora 3DII

Diego Miguel Picazo
Diciembre 2026
"""

from utils import crear_menu, leer_float, leer_int, leer_cadena
from funciones import calcular_costes
from classes import Impresora3D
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
            impresora = leer_cadena ("Introduzca la impresora que va a utilizar {CR10, A8}: ")
            filamento = leer_cadena ("Filamento que va a utilizar (ABS, ASA, PETG, PLA, TPU...): ")
            horas_slicer = leer_float("Horas en imprimir estimadas por el slicer (tipo float): ")
            gramos_slicer = leer_int("Gramos consumidos estimados por el slicer(tipo int): ")
            horas_mano_de_obra = leer_float("Introduzca las horas de mano de obra estimadas: ")

            #Falta obtener el precio del filamento
            precio_filamento = 16,00
            calcular_costes (impresora, precio_filamento, horas_slicer, gramos_slicer, horas_mano_de_obra)

            print(f"Debug: {impresora}, {filamento}, {horas_slicer}, {gramos_slicer}, {horas_mano_de_obra}")

        # OPCION 2 - Ver Impresoras
        elif opcion == 2:
            pass

        # OPCION 3 - Salir del programa
        elif opcion == 3:
            print ("Saliendo del programa...")
            break


if __name__ == "__main__":
    main()
