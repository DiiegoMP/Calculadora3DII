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

    def __init__ (self, marca: str = "", modelo: str = "", precio_compra: float = 0.0, consumo_vatios: int = 0, vida_util_horas: int = 2000, coste_mantenimiento: float = 0.0):

        self._marca = marca
        self._modelo = modelo
        self._precio_compra = precio_compra
        self._consumo_vatios = consumo_vatios
        self._vida_util_horas = vida_util_horas
        self._coste_mantenimiento = coste_mantenimiento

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
    def precio_compra(self) -> float:
        return self._precio_compra

    @precio_compra.setter
    def precio_compra(self, valor: float) -> None:
        self._precio_compra = valor


    @property
    def consumo_vatios (self) -> float:
        return self._consumo_kw

    @consumo_vatios.setter
    def consumo_vatios (self, valor: float) -> None:
        self._consumo_vatios = valor

    @property
    def consumo_kw (self) -> float:
        #Convertimos automaticamente de vatios a kw
        return self._consumo_vatios / 1000


    @property
    def vida_util_horas (self) -> int:
        return self._vida_util_horas

    @vida_util_horas.setter
    def vida_util_horas (self, valor: int) -> None:
        self._vida_util_horas = valor


    @property
    def coste_mantenimiento (self) -> float:
        return self._coste_mantenimiento

    @coste_mantenimiento.setter
    def coste_mantenimiento (self, valor: float) -> None:
        self._coste_mantenimiento = valor


    @property
    #La amortización la calcularemos de manera dinámica.
    def amortizacion_hora (self) -> float:
        # Coste por hora del desgaste de la impresora
        if self._vida_util_horas <= 0:
            return 0.0

        #Sumamos el coste de mantenimiento de la impresora para conocer el gasto de la propia impresora.
        return round ((self._precio_compra / self._vida_util_horas) + self._coste_mantenimiento , 4) 


    #Cómo se verá el objeto cuando lo imprimimos por pantalla
    def __str__ (self) -> str:
        return (
            f"--- {self._marca} {self._modelo} ---"
            f"\nPrecio de compra: {self._precio_compra}€ "
            f"\nConsumo: {self._consumo_vatios}w "
            f"\nVida útil: {self._vida_util_horas}h"
            f"\nAmortización por hora: {self.amortizacion_hora}€/h"
        )


class Filamento:
    """
    Clase Base para los filamentos
    Representa la ficha de un filamento.
    """

    def __init__ (self, tipo: str = "", precio: float = 0.0, gramos: int = 1000):
        self._tipo = tipo
        self._precio = precio
        self._gramos = gramos

    @property
    def tipo (self) -> str:
        return self._tipo

    @tipo.setter 
    def tipo (self, valor: str) -> None:
        self._tipo = valor


    @property
    def precio (self) -> float:
        return self._precio

    @precio.setter
    def precio (self, valor: float) -> None:
        self._precio = valor


    @property
    def gramos (self) -> int:
        return self._gramos

    @gramos.setter
    def gramos (self, valor: int) -> None:
        self._gramos = valor

    #El precio por gramo los calcularemos de manera dinámica
    @property
    def precio_gramo(self) -> float:
        if self._gramos <= 0:
            #Prevenimos dividir entre 0
            return 0.0
        else:
            return round (self._precio / self._gramos, 4)

    #Como se verá Filamento cuando se imprima por pantalla
    def __str__ (self) -> str:
        return (
            f"--- {self._tipo} ---"
            f"\nPrecio: {self._precio}€"
            f"\nPeso de la bobina: {self._gramos}g"
            f"\nPrecio por gramo: {self.precio_gramo}€/h"
        )