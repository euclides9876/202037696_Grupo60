# ESCENARIO 3: Medidor de Flujo Ultrasónico para Hidrocarburos (TUF-2000M)
# Este diccionario simula el mapa de registros Modbus del TUF-2000M.
# Cada clave representa una dirección de memoria en hexadecimal.
# Dentro de cada clave, se definieron parámetros técnicos como unidad, factor de escala y tipo de registro.

modbus_tuf = {
    "0x01": {  # Registro de caudal instantáneo
        "unit": "m3/h",          # Unidad de medida: metros cúbicos por hora
        "multiplier": 0.1,       # Factor de escala aplicado al valor leído
        "modbus_type": "Holding" # Tipo de registro Modbus: Holding Register
    },
    "0x03": {  # Registro de velocidad del fluido
        "unit": "m/s",           # Unidad de medida: metros por segundo
        "multiplier": 0.01,    # Factor de escala aplicado al valor leído
        "modbus_type": "Input"   # Tipo de registro Modbus: Input Register
    },
    "0x09": {  # Registro de totalizador positivo
        "unit": "m3",            # Unidad de medida: metros cúbicos acumulados
        "multiplier": 1.0,      # Factor de escala (sin ajuste adicional)
        "modbus_type": "Holding" # Tipo de registro Modbus: Holding Register
    }
}
# Consulta dinámica con control de intentos
max_intentos = 3
intento = 0

while intento < max_intentos:
    clave = input("Ingrese dirección (ej. 0x01) o 'salir': ").strip().lower()
    if clave == "salir":
        print("Consulta finalizada.")
        break

    registro = modbus_tuf.get(clave)
    if registro:
        print(f"\nRegistro {clave} encontrado:")
        print(f"  Unidad: {registro['unit']}")
        print(f"  Multiplicador: {registro['multiplier']}")
        print(f"  Tipo Modbus: {registro['modbus_type']}\n")
        break
    else:
        print("❌ Dirección no encontrada. Intente nuevamente.\n")
        intento += 1

if intento == max_intentos:
    print("Número máximo de intentos alcanzado. Consulta terminada.")
