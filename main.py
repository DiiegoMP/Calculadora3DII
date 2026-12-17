"""
Calculadora 3DII

Diego Miguel Picazo
Diciembre 2026
"""


from data import impresoras, filamentos, MARGEN_BENEFICIO
from utils import crear_menu, leer_float, leer_int
from funciones import calcular_costes_produccion, seleccionar_impresora, seleccionar_filamento
from menus import submenu_gestion_impresoras

import time

def main():
    #Función main que mostrará un menú de opciones

    opciones_menu = [
        "Calcular costes",
        "Gestionar impresoras",
        "Mostrar filamentos",
        "Salir",
    ]
    #Limpiamos la terminal
    print ("\n" * 100)
    print ("\n¡Bienvenido a la Calculadora 3DII!")

    while True:

        opcion = crear_menu(opciones_menu)

        # OPCION 1 - Calcular costes
        if opcion == 1:
            #Creamos una lista con las impresoras y los filamentos y creamos un menú con las que hay


            impresora_seleccionada = seleccionar_impresora ()
            filamentos_seleccionado = seleccionar_filamento ()

            horas_slicer = leer_float("Horas estimadas por el slicer: ")
            gramos_slicer = leer_int("Gramos consumidos estimados por el slicer: ")
            horas_mano_de_obra = leer_float("Horas de mano de obra: ")

            resultado = calcular_costes_produccion (impresora_seleccionada, filamentos_seleccionado, horas_slicer, gramos_slicer, horas_mano_de_obra)

            print (f"\nTotal horas de impresión: {resultado['total_horas']} horas")
            print (f"Amortización impresora: {resultado['coste_amortizacion']}€")
            print (f"Total gasto de filamento: {resultado['total_gramos']} gramos, {resultado['coste_filamento']}€")
            print (f"Gasto de luz: {resultado['gasto_luz']} kWh, {resultado['coste_luz']}€")
            print (f"Coste mano de obra: {resultado['coste_mano_obra']}€")
            print ("\n======================")

            print (f"\nCoste total de producción: {resultado['coste_total']}€")
            print (f"Precio de venta con un {MARGEN_BENEFICIO*100}% de beneficio: {resultado['precio_venta']}")   

            input ("Pulse intro para continuar...")       
        # FIN OPCIÓN 1

        # OPCION 2 - Gestión impresoras
        elif opcion == 2:
            submenu_gestion_impresoras()
        # FIN OPCIÓN 2

        # OPCION 3 - Ver filamentos
        elif opcion == 3:
            print ("\n === FILAMENTOS GUARDADOS ===")
            for filamento in filamentos.values():
                print(filamento)
                print()


        # OPCION 4 - Salir del programa
        elif opcion == 4:
            print ("Saliendo del programa...")
            break

        #input ("\nPulse intro para continuar...")    
        time.sleep (1)

if __name__ == "__main__":
    main()