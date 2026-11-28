
from abc import ABC, abstractmethod


# INTERFAZ
# Define las operaciones que todos los productos
# deben implementar para administrar el inventario.
class Inventariable(ABC):

    @abstractmethod
    def Vender(self, cantidad):
        pass

    @abstractmethod
    def Surtir(self, cantidad):
        pass


# CLASE ABSTRACTA
# Es la clase padre de todos los productos.
# Implementa la interfaz Inventariable.
class Producto(Inventariable):

    def __init__(self, id_producto, nombre, precio, cantidad_stock):
        # Atributos comunes de todos los productos.
        self.id = id_producto
        self.nombre = nombre
        self.precio = precio
        self.cantidad_stock = cantidad_stock

    # Método abstracto que cada clase derivada debe implementar.
    @abstractmethod
    def obtener_detalles(self):
        pass

    # Método para vender productos.
    # Reduce el inventario cuando la venta es válida.
    def Vender(self, cantidad):

        if cantidad <= 0:
            print("Error: La cantidad debe ser mayor a cero.")

        elif cantidad <= self.cantidad_stock:
            self.cantidad_stock -= cantidad

            print(
                f"VENTA EXITOSA: Se vendieron {cantidad} "
                f"unidades de '{self.nombre}'."
            )

        else:
            print(
                f"No hay suficiente stock de '{self.nombre}' "
                f"para vender {cantidad} unidades."
            )

    # Método para surtir el inventario.
    # Aumenta las existencias cuando la cantidad es válida.
    def Surtir(self, cantidad):

        if cantidad <= 0:
            print("Error: La cantidad debe ser mayor a cero.")

        else:
            self.cantidad_stock += cantidad

            print(
                f"Inventario actualizado: se agregaron "
                f"{cantidad} unidades a '{self.nombre}'."
            )
