#Importamos la clase padre Producto 
from producto import Producto
#Clase hija que hereda de padre 
class BujiaNGK (Producto):
    def __init__(self, id_producto, nombre, precio, cantidad_stock,material):
        #super () reutiliza el constructor de la clase padre 
        super().__init__(id_producto, nombre, precio, cantidad_stock)
        #Atributo exclusico de esta clse 
        self.material = material 
    def obtener_detalles(self):
        return super().obtener_detalles() + f"|Marca: NGK| \n Material:{self.material}"
    def tipo_bujia(self):
        print(f"La bujia NGK es de material {self.material}.")