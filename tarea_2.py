# ESCENARIO 5: Gestión de Voltaje en Banco de Baterías (sensor INA219)

voltios = float(input("Ingrese el voltaje inicial de la batería: "))
chequeo_baterias = True

muestras = 0
max_muestras = 20

while chequeo_baterias and muestras < max_muestras:

    if voltios > 30:
        print("PELIGRO: Sobretensión extrema. Fusible abierto.")
        chequeo_baterias = False

    elif voltios < 21:
        print("Protección: Desconexión de carga por descarga")
        voltios += 1.0

    elif voltios >= 21 and voltios <= 27.5:
        print("Protección: Sistema operativo en flotación")
        voltios += 0.2

    else:
        print("Protección: Disipador térmico activado")
        voltios -= 1.5

    print(f"Voltaje actual: {voltios:.2f} V")
    muestras += 1

if not chequeo_baterias:
    print("Monitoreo finalizado por condición de sobretensión.")

elif muestras >= max_muestras:
    print("Monitoreo finalizado: límite de 20 muestras alcanzado.")
