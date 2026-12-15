"""
==========================
    funciones.py
==========================

Este archivo contiene todas las funciones necesarias para el funcionamiento del programa
"""

from classes import creality_cr10, anet_a8, pla, petg, asa, abs_filamento, tpu
from utils import leer_cadena, leer_float, leer_int

def calcular_costes ()-> float:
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
    horas_mano_de_obra = leer_float("Introduzca las horas de mano de obra estimadas: ")

    pass
