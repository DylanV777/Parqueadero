# Parqueadeo - Ingreso Y Salida De Vehiculos

p= 5
t = 10

print()
print("-----Bienvenido al parqueadero-----")
print(f"Contamos con una capacidad maxima de: {t}")
print(f"Actualmente hay disponibles: {t - p} puestos")
print()

while True:
    entrada = input("Ingrese si va a salir o entrar(Para entrar digite 1 y para salir digite 2): ")

    if p >= t and entrada == "1":
        print("Parqueadero lleno, no se permiten mas ingresos")
        
    elif p <= 0 and entrada == "2":
        print("No hay vehiculos en el parqueadero")

    elif entrada == "1":
        p = p + 1
        placa = input("Ingrese la placa de su vehiculo: ")
        print(f"Su puesto es el numero: {p}")
        
    elif entrada == "2":
        p = p - 1
        print("Gracias por elegirnos")
        print(f"{p} puestos restantes")
