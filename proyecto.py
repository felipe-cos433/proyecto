
empleados = {}

def registrar_empleado():
    id_empleado = input("Ingrese el ID del empleado: ")
    
    if id_empleado in empleados:
        print("❌ Ese ID ya está registrado.\n")
        return
    
    nombre = input("Ingrese el nombre: ")
    correo = input("Ingrese el correo: ")
    telefono = input("Ingrese el teléfono: ")
    valor_hora = float(input("Ingrese el valor por hora: "))
    horas = float(input("Ingrese el número de horas trabajadas: "))
    cargo = input("Ingrese el cargo: ")
    
    empleados[id_empleado] = {
        "nombre": nombre,
        "correo": correo,
        "telefono": telefono,
        "valor_hora": valor_hora,
        "horas": horas,
        "cargo": cargo
    }
    print("✅ Empleado registrado con éxito.\n")

def ver_empleados():
    if not empleados:
        print("⚠ No hay empleados registrados.\n")
        return
    
    print("\n📋 Lista de empleados:\n")
    for id_empleado, datos in empleados.items():
        salario = datos["horas"] * datos["valor_hora"]
        print(f"ID: {id_empleado} | Nombre: {datos['nombre']} | Cargo: {datos['cargo']} | Salario: ${salario:,.2f}")
    print("")

def total_nomina():
    if not empleados:
        print("⚠ No hay empleados registrados.\n")
        return
    
    total = sum(datos["horas"] * datos["valor_hora"] for datos in empleados.values())
    print(f"\n💰 Total de la nómina: ${total:,.2f}\n")

def eliminar_empleado():
    id_empleado = input("Ingrese el ID del empleado a eliminar: ")
    
    if id_empleado in empleados:
        del empleados[id_empleado]
        print("🗑 Empleado eliminado con éxito.\n")
    else:
        print("❌ No existe un empleado con ese ID.\n")


def menu():
    while True:
        print("===== MENÚ =====")
        print("1. Registrar empleado")
        print("2. Ver todos los empleados")
        print("3. Ver el total de la nómina")
        print("4. Eliminar empleado por ID")
        print("5. Salir")
        
        opcion = input("Seleccione una opción: ")
        
        if opcion == "1":
            registrar_empleado()
        elif opcion == "2":
            ver_empleados()
        elif opcion == "3":
            total_nomina()
        elif opcion == "4":
            eliminar_empleado()
        elif opcion == "5":
            print("👋 Saliendo del sistema...")
            break
        else:
            print("❌ Opción inválida.\n")


menu()
