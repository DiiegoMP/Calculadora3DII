"""
===============
    data.py
===============

VARIABLES TEMPORALES

La idea es tener un almacenamiento permanente de estas variables para poder crear, modificar o eliminar según convenga.
"""

from clases import Impresora3D, Filamento


MARGEN_USO_FILAMENTO = 0.05
MARGEN_HORAS = 0.1
MARGEN_ERROR = 0.08

PRECIO_HORA_MANO_DE_OBRA= 13
MARGEN_BENEFICIO = 0.30

PRECIO_KWH = 0.13


creality_cr10 = Impresora3D (
    "Creality", #Marca
    "CR10 v3", #Modelo
    430, #Precio de compra
    250, #Consumo en watios
    4000, #Horas de vida útil
    0.06 #Coste mantenimiento por hora
)

anet_a8 = Impresora3D (
    "Anet",
    "A8",
    150,
    200,
    2000,
    0.05
)


pla = Filamento (
    "PLA",
    20,
    1000)

abs_filamento = Filamento (
    "ABS",
    0)

petg = Filamento (
    "PETG",
    0)

asa = Filamento (
    "ASA",
    0)

tpu = Filamento (
    "TPU",
    0)



impresoras = {
    "CR10": creality_cr10,
    "A8": anet_a8
}

filamentos = {
    "PLA": pla,
    "ABS": abs_filamento,
    "PETG": petg,
    "ASA": asa,
    "TPU": tpu
}

