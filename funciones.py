"""
==========================
    funciones.py
==========================

Este archivo contiene todas las funciones necesarias para el funcionamiento del programa
"""

from classes import creality_cr10, anet_a8, pla, petg, asa, abs_filamento, tpu
from classes import Impresora3D, Filamento

def calcular_costes(impresora: str, precio_filamento: int, horas_slicer: float, gramos_slicer: int, horas_mano: int) -> float:
    """
    Función encargada de calcular los costes de un servicio de impresión
    Args:

        - Horas y uso de filamento estimado por el slicer
        - Horas de mano de obra
    
    Devuelve:
        - Costes de producción
    """
    pass
