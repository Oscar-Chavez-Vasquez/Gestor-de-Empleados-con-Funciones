def ingresar_datos():
    nombre = str(input('Ingrese nombre: '))
    edad = int(input('Ingrese edad: '))
    cargo = str(input('Ingrese cargo: '))
    sueldo_base = int(input('Ingrese sueldo base: '))
    porcentaje_bono = float(input('Ingrese porcentaje de bono (0 a 100): ')) / 100
    return nombre, edad, cargo, sueldo_base, porcentaje_bono

def calcular_bono(sueldo, porcentaje):
    total = sueldo + (sueldo * porcentaje)
    return total

def mostrar_resumen(nombre, edad, cargo, total):
    print("\n=== Resumen del Empleado ===")
    print(f"Nombre: {nombre}")
    print(f"Edad: {edad}")
    print(f"Cargo: {cargo}")
    print(f"Sueldo total (con bono): ${total:,.2f}")

def mostrar_mensaje_despedida():
    print("\n¡Gracias por usar el Gestor de Empleados!")
    print("¡Que tengas un excelente día! 🌟")

def menu():
    # Variables para controlar el flujo
    datos_empleado = None
    sueldo_total = None
    
    while True:
        print("\n=== Gestor de Empleados ===")
        print("1. Ingresar datos del empleado")
        print("2. Calcular bono")
        print("3. Mostrar resumen")
        print("4. Salir")
        
        opcion = input("\nSeleccione una opción: ")
        
        if opcion == "1":
            datos_empleado = ingresar_datos()
            print("✅ Datos almacenados correctamente")
            
        elif opcion == "2":
            if datos_empleado is None:
                print("❌ Primero debe ingresar los datos del empleado")
            else:
                nombre, edad, cargo, sueldo_base, porcentaje_bono = datos_empleado
                sueldo_total = calcular_bono(sueldo_base, porcentaje_bono)
                print("✅ Bono calculado correctamente")
                
        elif opcion == "3":
            if datos_empleado is None:
                print("❌ Primero debe ingresar los datos del empleado")
            elif sueldo_total is None:
                print("❌ Primero debe calcular el bono")
            else:
                nombre, edad, cargo, _, _ = datos_empleado
                mostrar_resumen(nombre, edad, cargo, sueldo_total)
                
        elif opcion == "4":
            mostrar_mensaje_despedida()
            break
            
        else:
            print("❌ Opción no válida. Por favor, intente nuevamente")

# Iniciar el programa
menu()