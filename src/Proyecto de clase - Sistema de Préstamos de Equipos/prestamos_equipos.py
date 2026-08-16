import datetime

# Diccionario principal de equipos
# Cada equipo tiene:
# - disponible: True/False
# - prestamos: lista de tuplas (usuario, fecha)
equipos = {
    "Laptop Dell": {"disponible": True, "prestamos": []},
    "Proyector Epson": {"disponible": True, "prestamos": []},
    "Tablet Samsung": {"disponible": True, "prestamos": []}
}

# 1. Mostrar equipos
def mostrar_equipos():
    print("\n=== Inventario de Equipos ===")
    for nombre, datos in equipos.items(): #desestructura el diccionario en nombre y datos para recorrerlo
        estado = "Disponible" if datos["disponible"] else "Prestado" #operador ternario para mostrar disponible o prestado
        print(f"- {nombre}: {estado}")
    print("=============================\n")

# 2. Registrar préstamo
def registrar_prestamo():
    mostrar_equipos()
    equipo = input("Ingrese el nombre exacto del equipo a prestar: ")
    if equipo not in equipos: #valida que el equipo si este en el diccionario
        print("❌ El equipo no existe en el sistema.")
        return
    if not equipos[equipo]["disponible"]: #valida que el equipo este disponible
        print("❌ El equipo ya está prestado.")
        return
    
    usuario = input("Ingrese el nombre del usuario: ")
    fecha = datetime.datetime.now().strftime("%Y-%m-%d %H:%M") #utiliza la fecha actual para el registro
    prestamo = (usuario, fecha)  # tupla inmutable
    equipos[equipo]["prestamos"].append(prestamo) #agrega el prestamo al registro del diccionario
    equipos[equipo]["disponible"] = False #cambia el estado del equipo a prestado
    print(f"✅ Préstamo registrado: {equipo} → {usuario} ({fecha})")

# 3. Devolver equipo
def devolver_equipo():
    equipo = input("Ingrese el nombre exacto del equipo a devolver: ")
    if equipo not in equipos: #valida que el equipo si este en el diccionario
        print("❌ El equipo no existe.")
        return
    if equipos[equipo]["disponible"]: # valida que el equipo a regresar no sea uno disponible
        print("❌ El equipo ya estaba disponible.")
        return
    
    equipos[equipo]["disponible"] = True
    print(f"✅ Equipo devuelto: {equipo}")

# 4. Ver historial
def ver_historial():
    print("\n=== Historial de Préstamos ===")
    for nombre, datos in equipos.items():
        print(f"\nEquipo: {nombre}")
        if datos["prestamos"]: #valida que el equipo tenga prestamos en el historial
            for usuario, fecha in datos["prestamos"]: #desestructura y muestra la información
                print(f"  - {usuario} ({fecha})")
        else:
            print("  Sin préstamos registrados")
    print("==============================\n")

# 5. Agregar equipo
def agregar_equipo():
    nuevo = input("Ingrese el nombre del nuevo equipo: ")
    if nuevo in equipos:
        print("❌ El equipo ya existe en el sistema.")
        return
    equipos[nuevo] = {"disponible": True, "prestamos": []}
    print(f"✅ Equipo agregado: {nuevo}")

# 6. Menú principal
def menu():
    while True: #ciclo para tener múltiples ejecuciones mientras no se presione 6
        print("\n=== Sistema de Préstamos de Equipos ===")
        print("1. Ver equipos disponibles")
        print("2. Registrar préstamo")
        print("3. Devolver equipo")
        print("4. Ver historial de préstamos")
        print("5. Agregar nuevo equipo")
        print("6. Salir")
        
        opcion = input("Seleccione una opción (1-6): ")
        
        if opcion == "1":
            mostrar_equipos()
        elif opcion == "2":
            registrar_prestamo()
        elif opcion == "3":
            devolver_equipo()
        elif opcion == "4":
            ver_historial()
        elif opcion == "5":
            agregar_equipo()
        elif opcion == "6":
            print("👋 Saliendo del sistema...")
            break
        else:
            print("❌ Opción inválida. Intente nuevamente.")

# Punto de entrada
if __name__ == "__main__":
    menu()
