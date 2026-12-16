"""
Calculadora 3DII

Diego Miguel Picazo
Diciembre 2026
"""

"""
    print (f"\nTotal horas de impresión: {total_horas} horas")
    print (f"Amortización impresora: {coste_amortizacion_impresora}€")
    print (f"Total gasto de filamento: {total_gramos} gramos, {coste_gasto_filamento}€")
    print (f"Gasto de luz: {gasto_luz} kWh, {coste_luz}€")
    print (f"Coste mano de obra: {coste_mano_de_obra}€")
    print ("\n======================")
    print (f"\nCoste total de producción: {coste_total_produccion}€")
    print (f"Precio de venta con un margen de beneficio de un {margen_beneficio*100}%: {precio_venta}")
"""


from data import impresoras, filamentos, MARGEN_BENEFICIO
from utils import crear_menu, leer_float, leer_int
from funciones import calcular_costes_produccion
import time

def main():
    #Función main que mostrará un menú de opciones

    opciones_menu = [
        "Calcular costes",
        "Mostrar impresoras",
        "Mostrar filamentos",
        "Salir",
    ]
    print ("\n" * 100)
    print ("\n¡Bienvenido a la Calculadora 3DII!")

    while True:

        opcion = crear_menu(opciones_menu)

        # OPCION 1 - Calcular costes
        if opcion == 1:

            lista_impresoras = list (impresoras.keys())
            indice_impresora = crear_menu (lista_impresoras, "--- Seleccione una impresora de la lista --- ") -1 #Obtenemos la entrada del usuario y le restamos uno para conocer en que índice real de la lista se encuentra la impresora elegida.
            impresora_seleccionada = impresoras[lista_impresoras[indice_impresora]]

            lista_filamentos = list (filamentos.keys())
            indice_filamento = crear_menu (lista_filamentos, "--- Seleccione un filamento de la lista ---") -1 #Obtenemos la entrada del usuario y le restamos uno para conocer en que índice real de la lista se encuentra la impresora elegida.
            filamentos_seleccionado = filamentos[lista_filamentos[indice_filamento]]

            horas_slicer = leer_float("Horas en imprimir estimadas por el slicer: ")
            gramos_slicer = leer_int("Gramos consumidos estimados por el slicer: ")
            horas_mano_de_obra = leer_float("Horas de mano de obra estimadas: ")

            resultado = calcular_costes_produccion (impresora_seleccionada, filamentos_seleccionado, horas_slicer, gramos_slicer, horas_mano_de_obra)

            print (f"\nTotal horas de impresión: {resultado['total_horas']} horas")
            print (f"Amortización impresora: {resultado['coste_amortizacion']}€")
            print (f"Total gasto de filamento: {resultado['total_gramos']} gramos, {resultado['coste_filamento']}€")
            print (f"Gasto de luz: {resultado['gasto_luz']} kWh, {resultado['coste_luz']}€")
            print (f"Coste mano de obra: {resultado['coste_mano_obra']}€")
            print ("\n======================")

            print (f"\nCoste total de producción: {resultado['coste_total']}€")
            print (f"Precio de venta con un {MARGEN_BENEFICIO*100}% de beneficio: {resultado['precio_venta']}")   

            input ("\nPulse intro para continuar...")


        # OPCION 2 - Ver impresoras
        elif opcion == 2:
            pass


        # OPCION 3 - Ver filamentos
        elif opcion == 3:
            pass


        # OPCION 4 - Salir del programa
        elif opcion == 4:
            print ("Saliendo del programa...")
            break
        
        time.sleep (1)

if __name__ == "__main__":
    main()
