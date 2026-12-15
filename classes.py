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
