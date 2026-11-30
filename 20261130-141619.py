productos = ["ARROZ", "HARINA", "ACEITE", "AZUCAR", "SAL", "LECHE"]
precios = [1.5, 0.8, 2.0, 1.2, 0.5, 1.0]
cantidades = [10, 20, 15, 25, 30, 12]
eliminados = []

opcion = ""

while opcion != "8":
    print("\n--- SISTEMA BASICO DE INVENTARIO ---")
    print("1. Ver inventario")
    print("2. Agregar producto nuevo")
    print("3. Buscar y modificar producto")
    print("4. Vender producto")
    print("5. Comprar producto")
    print("6. Calcular total en dólares del inventario")
    print("7. Eliminar producto")
    print("8. Salir")

    opcion = input("Seleccione una opción: ").strip().upper()

    if opcion == "1":
        if len(productos) == 0:
            print("No hay productos registrados en el inventario.")
        else:
            print("\n--- INVENTARIO ACTUAL ---")
            for numero, nombre in enumerate(productos, start=1):
                indice = numero - 1
                print(
                    f"{numero}. {nombre} | Precio: ${precios[indice]:.2f} | "
                    f"Cantidad: {cantidades[indice]}"
                )

    elif opcion == "2":
        nombre = input("Ingrese el nombre del producto: ").strip().upper()
        if nombre == "":
            print("El nombre del producto no puede estar vacío.")
        elif nombre in productos:
            print("El producto ya existe en el inventario.")
        else:
            precio = float(input("Ingrese el precio del producto: "))
            cantidad = int(input("Ingrese la cantidad del producto: "))
            if precio <= 0:
                print("El precio debe ser mayor que cero.")
            elif cantidad < 0:
                print("La cantidad debe ser mayor o igual a cero.")
            else:
                productos.append(nombre)
                precios.append(precio)
                cantidades.append(cantidad)
                print(f"Producto '{nombre}' agregado al inventario.")

    elif opcion == "3":
        nombre = input("Ingrese el nombre del producto a buscar: ").strip().upper()
        if nombre in productos:
            indice = productos.index(nombre)
            print(
                f"Producto encontrado: {productos[indice]} | "
                f"Precio: ${precios[indice]:.2f} | Cantidad: {cantidades[indice]}"
            )
            print("¿Qué dato desea modificar?")
            print("1. Nombre")
            print("2. Precio")
            print("3. Cantidad")
            dato = input("Seleccione una opción (1-3): ").strip().upper()

            if dato == "1":
                nuevo_nombre = input("Ingrese el nuevo nombre del producto: ").strip().upper()
                if nuevo_nombre == "":
                    print("El nuevo nombre no puede estar vacío.")
                elif nuevo_nombre in productos and productos.index(nuevo_nombre) != indice:
                    print("Ya existe otro producto con ese nombre.")
                else:
                    productos[indice] = nuevo_nombre
                    print("Nombre actualizado correctamente.")
            elif dato == "2":
                nuevo_precio = float(input("Ingrese el nuevo precio del producto: "))
                if nuevo_precio <= 0:
                    print("El precio debe ser mayor que cero.")
                else:
                    precios[indice] = nuevo_precio
                    print("Precio actualizado correctamente.")
            elif dato == "3":
                nueva_cantidad = int(input("Ingrese la nueva cantidad del producto: "))
                if nueva_cantidad < 0:
                    print("La cantidad debe ser mayor o igual a cero.")
                else:
                    cantidades[indice] = nueva_cantidad
                    print("Cantidad actualizada correctamente.")
            else:
                print("Opción de modificación no válida.")
        else:
            print("El producto no fue encontrado.")

    elif opcion == "4":
        nombre = input("Ingrese el nombre del producto a vender: ").strip().upper()
        if nombre in productos:
            indice = productos.index(nombre)
            cantidad_vender = int(input("Ingrese la cantidad a vender: "))
            if cantidad_vender <= 0:
                print("La cantidad a vender debe ser mayor que cero.")
            elif cantidad_vender > cantidades[indice]:
                print("No hay suficiente stock para realizar la venta.")
            else:
                cantidades[indice] = cantidades[indice] - cantidad_vender
                total_venta = cantidad_vender * precios[indice]
                print(
                    f"Venta realizada. Monto total: ${total_venta:.2f} | "
                    f"Existencia restante de '{productos[indice]}': {cantidades[indice]}"
                )
        else:
            print("El producto no se encuentra en el inventario.")

    elif opcion == "5":
        nombre = input("Ingrese el nombre del producto a comprar: ").strip().upper()
        if nombre in productos:
            indice = productos.index(nombre)
            cantidad_comprar = int(input("Ingrese la cantidad a comprar: "))
            if cantidad_comprar <= 0:
                print("La cantidad a ingresar debe ser mayor que cero.")
            else:
                cantidades[indice] = cantidades[indice] + cantidad_comprar
                print(
                    f"Se han ingresado {cantidad_comprar} unidades de '{productos[indice]}'. "
                    f"Nueva existencia: {cantidades[indice]}"
                )
        else:
            print("El producto no existe. Primero debe registrarlo como producto nuevo.")

    elif opcion == "6":
        total_inventario = 0.0
        for i in range(len(productos)):
            total_inventario = total_inventario + (precios[i] * cantidades[i])
        print(f"El total en dólares del inventario es: ${total_inventario:.2f}")

    elif opcion == "7":
        nombre = input("Ingrese el nombre del producto a eliminar: ").strip().upper()
        if nombre in productos:
            indice = productos.index(nombre)
            eliminados.append(productos[indice])
            productos.pop(indice)
            precios.pop(indice)
            cantidades.pop(indice)
            print(f"Producto '{nombre}' eliminado del inventario.")
            print("Productos eliminados hasta el momento:", eliminados)
        else:
            print("El producto no se encuentra en el inventario.")

    elif opcion == "8":
        print("Saliendo del sistema de inventario. ¡Hasta luego!")

    else:
        print("Opción no válida. Intente de nuevo.")





        