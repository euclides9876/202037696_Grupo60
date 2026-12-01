# ESCENARIO 2: Giroscopio e Inclinometro de Maquinaria Pesada (MPU6050)
# Diccionario anidado corregido: sin claves duplicadas, sintaxis valida
# y tipos de dato ajustados a lo especificado por el datasheet

registro_mpu = {
    "0x3B": {"register_name": "ACCEL_XOUT_H", "bit_mask": 0xFF, "sampling_rate": 1000},
    "0x3D": {"register_name": "ACCEL_YOUT_L", "bit_mask": 0xE0, "sampling_rate": 1000},
    "0x6B": {"register_name": "PWR_MGMT_1", "bit_mask": 0x40, "sampling_rate": 100},
}

MAX_INTENTOS = 5  # Control numerico para evitar desbordamientos de memoria

intentos = 0
while intentos < MAX_INTENTOS:
    direccion = input("Ingrese la direccion hexadecimal del registro (ej. 0x3B) o 'salir': ").strip()

    if direccion.lower() == "salir":
        print("Consulta finalizada por el usuario.")
        break

    especificacion = registro_mpu.get(direccion)

    if especificacion is not None:
        print(f"Registro: {especificacion['register_name']}")
        print(f"  bit_mask: {hex(especificacion['bit_mask'])}")
        print(f"  sampling_rate: {especificacion['sampling_rate']} Hz")
    else:
        print(f"Direccion '{direccion}' no encontrada en el mapa de registros.")

    intentos += 1
else:
    print("Limite de intentos alcanzado. Consulta cerrada por seguridad de memoria.")
