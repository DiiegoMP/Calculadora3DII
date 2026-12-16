"""
==========================
    funciones.py
==========================

Este archivo contiene todas las funciones necesarias para el funcionamiento del programa
"""

from data import MARGEN_ERROR, MARGEN_HORAS, MARGEN_USO_FILAMENTO, PRECIO_HORA_MANO_DE_OBRA,PRECIO_KWH, MARGEN_BENEFICIO, impresoras, filamentos
from clases import Impresora3D, Filamento
from utils import crear_menu


def calcular_costes_produccion (impresora: Impresora3D, filamento: Filamento, horas_slicer: float, gramos_slicer: int, horas_mano_de_obra: float)-> dict:
    """
    Función encargada de calcular los costes de un servicio de impresión
    Args:

        - Impresora usada
        - Filamento usado
        - Horas y uso de filamento estimado por el slicer
        - Horas de mano de obra
    
    Devuelve:
        - Diccionario con todos los costes
    """


    #Aplicamos factores del margen de gramos usados y horas
    total_horas = horas_slicer * (1+MARGEN_HORAS)
    total_gramos = gramos_slicer *(1+MARGEN_USO_FILAMENTO)

    coste_filamento = total_gramos * filamento.precio_gramo

    gasto_luz = total_horas * impresora.consumo_kw
    coste_luz = gasto_luz * PRECIO_KWH

    coste_amortizacion = total_horas * impresora.amortizacion_hora
    coste_mano_obra = PRECIO_HORA_MANO_DE_OBRA * horas_mano_de_obra
    

    coste_total = coste_filamento + coste_amortizacion + coste_luz + coste_mano_obra
    precio_venta = coste_total * (1+MARGEN_BENEFICIO)

    return {
        "total_horas": round (total_horas, 2),
        "total_gramos": round (total_gramos, 2),
        "coste_filamento": round (coste_filamento, 2),
        "gasto_luz": round (gasto_luz, 2),
        "coste_luz": round (coste_luz, 2),
        "coste_amortizacion": round (coste_amortizacion, 2),
        "coste_mano_obra": round (coste_mano_obra, 2),
        "coste_total": round (coste_total, 2),
        "precio_venta": round (precio_venta, 2)
    }
    

def seleccionar_impresora ():

    lista_impresoras = list (impresoras.keys())
    indice_impresora = crear_menu (lista_impresoras, "--- Seleccione una impresora de la lista --- ") -1 #Obtenemos la entrada del usuario y le restamos uno para conocer en que índice real de la lista se encuentra la impresora elegida.
    
    return impresoras[lista_impresoras[indice_impresora]]


def seleccionar_filamento ():
    
    lista_filamentos = list (filamentos.keys())
    indice_filamento = crear_menu (lista_filamentos, "--- Seleccione un filamento de la lista ---") -1 #Obtenemos la entrada del usuario y le restamos uno para conocer en que índice real de la lista se encuentra la impresora elegida.
            
    return filamentos[lista_filamentos[indice_filamento]]