from producto import Producto
#CLASE DERIVADA DE PRODUCTO 
class FiltroAceite(Producto):
    def __init__(self, id_producto, nombre, precio, cantidad_stock, tipo_filtro):
        super().__init__(id_producto, nombre, precio, cantidad_stock)
        self.tipo_filtro = tipo_filtro
    #SOBRESCRIBE EL MÉTODO ABSTRACTO DE PRODUCTO
    def obtener_detalles(self):
        return (
            f"ID: {self.id}|"
            f"Producto: {self.nombre}|"
            f"Tipo de filtro: {self.tipo_filtro}|"
            f"Precio: ${self.precio:.2f}|"
            f"Stock: {self.cantidad_stock} unidades"
        )
