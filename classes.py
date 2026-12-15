"""
==========================
    classes.py
==========================

Modelos de datos para el sistema.
"""

class Impresora3D:
    """
    Clase Base de una impresora3D.
    Representa la ficha de una impresora.
    """

    def __init__ (self, marca: str = "", modelo: str = "", precio_compra: int = 0):
        self._marca = marca
        self._modelo = modelo
        self._precio_compra = precio_compra

    # PROPIEDADES (GETTERS Y SETTERS)

    @property
    def marca(self) -> str:
        return self._marca

    @marca.setter
    def marca(self, valor: str) -> None:
        self._marca = valor

    @property
    def modelo(self) -> str:
        return self._modelo

    @modelo.setter
    def modelo(self, valor: str) -> None:
        self._modelo = valor

    @property
    def precio_compra(self) -> int:
        return self._precio_compra

    @modelo.setter
    def precio_compra(self, valor: int) -> None:
        self._precio_compra = valor


class Filamento:
    """
    Clase Base para los filamentos
    Representa la ficha de un filamento.
    """

    def __init__ (self, tipo: str = "", precio: float = 0):
        self._tipo = tipo
        self._precio = precio

    @property
    def tipo (self) -> str:
        return self._tipo

    @tipo.setter 
    def tipo(self, valor: str) -> None:
        self._tipo = valor

    @property
    def precio (self) -> float:
        return self._precio

    @precio.setter
    def precio(self, valor: float) -> None:
        self._precio = valor


#Variables temporales hasta tener gestión de las mismas y guardado permanente.
CrealityCR10 = Impresora3D ("Creality", "CR10 v3", 430)
AnetA8 = Impresora3D ("Anet", "A8", 150)

PLA = Filamento ("PLA", 0)
ABS = Filamento ("ABS", 0)
PETG = Filamento ("PETG", 0)
ASA = Filamento ("ASA", 0)
TPU = Filamento ("TPU", 0)