#Importamos la clase padre 
from producto import Producto
#Clase hija que hereda de padre 
class BujiaBOSCH (Producto):
    def __init__(self, id_producto, nombre, precio, cantidad_stock,tecnologia):
        super().__init__(id_producto, nombre, precio, cantidad_stock)
        #Atributo exclusivo de esta clase 
        self.tecnologia = tecnologia 
    def obtener_detalles(self):
        return super().obtener_detalles() +f"| Marca BOSCH | \n Tecnología. {self.tecnologia}"
    #Método exclusivo de la subclase bujiaBOSH
    def verificar_tecnologia(self):
        print(f"La {self.nombre} cuenta con tecnología {self.tecnologia} de alto rendimiento.")