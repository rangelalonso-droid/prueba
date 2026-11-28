from producto import Producto
#CLASE DERIVADA DE PRODUCTO 
class FiltroAire(Producto):
    def __init__(self, id_producto, nombre, precio, cantidad_stock, material):
        super().__init__(id_producto, nombre, precio, cantidad_stock)
        self.material = material
    #SOBRESCRIBE EL MÉTODO ABSTRACTO DE PRODUCTO
    def obtener_detalles(self):
        return (
            f"ID: {self.id}|"
            f"Producto: {self.nombre}|"
            f"Material: {self.material}|"
            f"Precio: ${self.precio:.2f}|"
            f"Stock: {self.cantidad_stock} unidades"
        )
