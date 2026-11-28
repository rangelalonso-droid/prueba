# Importamos las clases del sistema 
from bujia import Bujia 
from FiltroAceite import FiltroAceite 
from FiltroAire import FiltroAire

print("---SISTEMA DE INVENTARIO---\n")  

# CREAMOS PRODUCTOS DE DIFERENTES CLASES. TODOS HEREDAN DE PRODUTO  
producto1 = Bujia  (3357, "Bujia NGK", 47.50, 20, "Cobre") 
producto2 = Bujia (8765, "Bujia NGK", 99.20, 24,"Platino")
producto3 = FiltroAceite (18003, "SL4400", 119.00, 4, "Cartucho")
producto4 = FiltroAceite (18005, "SL4400XL", 199.45, 3,"Cartucho sintetico")
producto5 = FiltroAire (14025, "ST6900", 99.00, 5,"Papel")
producto6 = FiltroAire (14026, "ST6900C", 199.00, 3,"Carbón activado")

# Diccionario para facilitar la selección del inventario
inventario = {
    "1": producto1,
    "2": producto2,
    "3": producto3,
    "4": producto4,
    "5": producto5,
    "6": producto6
}

# Menú interactivo usando while
while True:
    print("\n==================================")
    print("MENÚ")
    print("==================================")
    print("A. Ver cantidad en stock") 
    print("B. Registrar venta") 
    print("C. Surtir inventario") 
    print("D. Salir del menú")
    
    opcion = input("Seleccione una opción: ").upper() # .upper() ayuda si el usuario escribe en minúscula
    
    if opcion == "A":
        print("\n---Estado actual del inventario---")
        #POLIMORFISMO: CADA OBJETO EJECUTA SU PROPIA VERSIÓN 
        for producto in inventario.values():
            print(producto.obtener_detalles())
    #REGISTRAR UNA VENTA    
    elif opcion == "B":
        print("\n---Registrar Venta---")
        for clave, producto in inventario.items():
            print(f"{clave}. {producto.nombre}")
        prod_opcion =input ("Seleccione el produto a vender: ")
        
        if prod_opcion in inventario:
            try:
                cantidad = int(input("Cantidad a vender: "))
                inventario[prod_opcion].Vender(cantidad)
            except ValueError:
                print("ERROR: Ingrese un valor válido.")
        else:
            print("Opción de producto no válida.")
            
    elif opcion == "C":
        print("\n---Agregar al Inventario---")
        for clave, producto in inventario.items():
            print(f"{clave}. {producto.nombre}")
        prod_opcion = input ("Seleccione el producto a surtir: ")
        
        if prod_opcion in inventario:
            try:
                cantidad = int(input("Cantidad a surtir: "))
                inventario[prod_opcion].Surtir(cantidad)
            except ValueError:
                print("ERROR: Por favor ingrese un valor válido.")
        else:
            print("Opción de producto no válida.")
            
    elif opcion == "D":
        print("\n---¡Hasta luego!---")
        break  
        
    else:
        print("Opción inválida: Por favor ingrese alguna letra de la A-D.")