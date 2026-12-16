"""
==========================
    funciones.py
==========================

Este archivo contiene todas las funciones necesarias para el funcionamiento del programa
"""

from classes import creality_cr10, anet_a8, pla, petg, asa, abs_filamento, tpu, margen_error, margen_horas, margen_uso_filamento, precio_hora_mano_de_obra, precio_kwh
from utils import leer_cadena, leer_float, leer_int

def calcular_costes ()-> None:
    """
    Función encargada de calcular los costes de un servicio de impresión
    Args:

        - Horas y uso de filamento estimado por el slicer
        - Horas de mano de obra
    
    Devuelve:
        - Costes de producción
    """
    impresora = leer_cadena ("Introduzca la impresora que va a utilizar {CR10, A8}: ")
    filamento = leer_cadena ("Filamento que va a utilizar (ABS, ASA, PETG, PLA, TPU...): ")
    horas_slicer = leer_float("Horas en imprimir estimadas por el slicer (tipo float): ")
    gramos_slicer = leer_int("Gramos consumidos estimados por el slicer(tipo int): ",)
    horas_mano_de_obra = leer_float("Horas de mano de obra estimadas: ")

    #Aplicamos factores del margen de gramos usados y horas
    total_horas = horas_slicer * (1+margen_horas)
    total_gramos = gramos_slicer *(1+margen_uso_filamento)

    coste_gasto_filamento = calcular_gasto_filamento (filamento, total_gramos)

    #CREALITY CR10 v3
    if impresora == "CR10":
        gasto_luz = total_horas * creality_cr10.consumo_kw
        coste_luz = round (gasto_luz * precio_kwh, 2)
        coste_amortizacion_impresora = round (total_horas * creality_cr10.amortizacion_hora, 2)


    coste_mano_de_obra = round (precio_hora_mano_de_obra * horas_mano_de_obra, 2)
    coste_total_produccion = round (coste_gasto_filamento + coste_amortizacion_impresora + coste_luz + coste_mano_de_obra, 2)


    print (f"\nTotal horas de impresión: {total_horas} horas")
    print (f"Total gasto de filamento: {total_gramos} gramos, {coste_gasto_filamento}€")
    print (f"Gasto de luz: {gasto_luz} kWh, {coste_luz}€")
    print (f"Amortización impresora: {coste_amortizacion_impresora}€")
    print (f"Coste mano de obra: {coste_mano_de_obra}€")
    print ("\n======================")
    print (f"\nCoste totales de producción: {coste_total_produccion}€")


def calcular_gasto_filamento (tipo: str, total_gramos: float) -> float:
    """
    Función encargada de calcular el coste del gasto de filamento en función del tipo.
    Args:
        - tipo: string con el tipo de filamento
        - total_gramos: gramos que consume según el slicer con un margen ya aplicado

    Devuelve:
        - coste_gasto_filamento: float con el coste del gasto de filamento
    """


    if tipo == "PLA":
        gasto_filamento = total_gramos * pla.precio_gramo

    elif filamento == "ABS":
        gasto_filamento = total_gramos * abs_filamento.precio_gramo

    elif filamento == "ASA":
        gasto_filamento = total_gramos * asa.precio_gramo 

    elif filamento == "PETG":
        gasto_filamento = total_gramos * petg.precio_gramo

    elif filamento == "TPU":
        gasto_filamento = total_gramos * tpu.precio_gramo

    else:
        gasto_filamento = 0.0
        return gasto_filamento

    return round (gasto_filamento, 2)

    