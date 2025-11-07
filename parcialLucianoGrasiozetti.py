from abc import ABC, abstractmethod

class DescuentoStrategy(ABC):
    @abstractmethod
    def aplicar(self, precio_unit, cantidad):
        pass

class SinDescuento(DescuentoStrategy):
    def aplicar(self, precio_unit, cantidad):
        return precio_unit * cantidad

class DescuentoPorCantidad(DescuentoStrategy):
    def aplicar(self, precio_unit, cantidad):
        total = precio_unit * cantidad
        if cantidad >= 5:
            return total * 0.90
        return total

class DescuentoFijo(DescuentoStrategy):
    def __init__(self, monto):
        self.monto = monto

    def aplicar(self, precio_unit, cantidad):
        total = precio_unit * cantidad
        return (total - self.monto, 0)

class DescuentoPorTemporada(DescuentoStrategy):

    def __init__(self, porcentaje):
        self.porcentaje = porcentaje 

    def aplicar(self, precio_unit, cantidad):
        total = precio_unit * cantidad
        return total * (1 - self.porcentaje)


class ItemVenta(ABC):
    def __init__(self, nombre, precio, estrategia = None):
        self._nombre = nombre
        self._precio = precio
        self._estrategia = estrategia or SinDescuento() 

    def set_estrategia(self, nueva_estrategia):
        self._estrategia = nueva_estrategia

    @abstractmethod
    def calcular_total(self, cantidad):
        pass
class ProductoFisico(ItemVenta):
    def calcular_total(self, cantidad):
        subtotal = self._estrategia.aplicar(self._precio, cantidad)
        return subtotal 

class ServicioDigital(ItemVenta):
    def calcular_total(self, cantidad):
        subtotal = self._estrategia.aplicar(self._precio, cantidad)
        return subtotal

class SuscripcionPremium(ItemVenta):
    def calcular_total(self, cantidad):
        return self._estrategia.aplicar(self._precio, cantidad)
    
remera = ProductoFisico("remera roja", 500)
print(remera.calcular_total(3)) #sin descuento aplicado

remera.set_estrategia(DescuentoPorCantidad())
print(remera.calcular_total(5)) #descuento minimo aplicado

remera.set_estrategia(DescuentoPorTemporada(0.30))
print(remera.calcular_total(2)) #descuento por temporada

