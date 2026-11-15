# Importamos las clases derivadas que heredan de la clase base Producto
from bujia_ngk import BujiaNGK
from bujia_bosch import BujiaBOSCH  

print("---SISTEMA DE INVENTARIO---\n")  

# Instanciación de objetos
producto1 = BujiaNGK(3357, "Bujia NGK", 47.50, 20, "Cobre")
producto2 = BujiaNGK(8765, "Bujia NGK", 99.20, 24,"Platino")
producto3 = BujiaBOSCH(9817, "Bujia BOSCH", 134.99, 16,"Platino")
producto4 = BujiaBOSCH(6789, "Bujia BOSCH", 58.00, 20,"Cobre")

# Diccionario para facilitar la selección del inventario
inventario = {
    "1": producto1,
    "2": producto2,
    "3": producto3,
    "4": producto4
}

# Menú interactivo usando while
while True:
    print("\n==================================")
    print("MENÚ")
    print("==================================")
    print("A. Ver cantidad en stock") #Método sobrescrito
    print("B. Registrar venta") #Método heredado
    print("C. Surtir inventario") #Método heredado
    print("D. Ver especificaciones técnicas") #Métodos exclusivos
    print("E. Salir del menú")
    
    opcion = input("Seleccione una opción: ").upper() # .upper() ayuda si el usuario escribe en minúscula
    
    if opcion == "A":
        print("\n---Estado actual del inventario---")
        #Llama al métod obtener_detalles de cada clase hija
        for item in inventario.values():
            print(item.obtener_detalles())
        
    elif opcion == "B":
        print("\n---Registrar Venta---")
        for clave, item in inventario.items():
            print(f"{clave}. {item.nombre}")
        prod_opcion =input ("Seleccione el produto a vender: ")
        
        if prod_opcion in inventario:
            try:
                cantidad = int(input("Cantidad a vender: "))
                inventario[prod_opcion].vender(cantidad)
            except ValueError:
                print("ERROR: Ingrese un valor válido.")
        else:
            print("Opción de producto no válida.")
            
    elif opcion == "C":
        print("\n---Agregar al Inventario---")
        for clave, item in inventario.items():
            print(f"{clave}. {item.nombre}")
        prod_opcion = input ("Seleccione el producto a surtir: ")
        
        if prod_opcion in inventario:
            try:
                cantidad = int(input("Cantidad a surtir: "))
                inventario[prod_opcion].surtir(cantidad)
            except ValueError:
                print("ERROR: Por favor ingrese un valor válido.")
        else:
            print("Opción de producto no válida.")
            
    elif opcion == "D":
        print("\n ---Especificaciones exclusivas por marca---")
        #Métodos uncos de cada subclase
        producto1.tipo_bujia()
        producto2.tipo_bujia()
        producto3.verificar_tecnologia()
        producto4.verificar_tecnologia()

    elif opcion == "E":
        print("\n---¡Hasta luego!---")
        break  
        
    else:
        print("Opción inválida: Por favor ingrese alguna letra de la A-E.")