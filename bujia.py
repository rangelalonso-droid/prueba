from producto import Producto
#CLASE DERIVADA DE PRODUCTO 
class Bujia(Producto):
    def __init__(self, id_producto, nombre, precio, cantidad_stock, tipo_bujia):
        super().__init__(id_producto, nombre, precio, cantidad_stock)
        self.tipo_bujia = tipo_bujia
    #SOBRESCRIBE EL MÉTODO ABSTRACTO DE PRODUCTO
    def obtener_detalles(self):
        return (
            f"ID: {self.id}|"
            f"Producto: {self.nombre}|"
            f"Tipo: {self.tipo_bujia}|"
            f"Precio: ${self.precio:.2f}|"
            f"Stock: {self.cantidad_stock} unidades"
        )
