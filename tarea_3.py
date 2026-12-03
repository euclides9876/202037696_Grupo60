# ESCENARIO 5: controlador de carga solar fotovoltaica

mppt_phocos = {
    "0x10": {"hardware_source": "PV_ARRAY", "max_safe_value": 150.0, "system_flag": True},
    "0x11": {"hardware_source": "BATTERY", "max_safe_value": 60.0, "system_flag": True},
    "0x15": {"hardware_source": "LOAD_RELAY", "max_safe_value": 20.0, "system_flag": False}
}

print("=== CONSULTA DE REGISTROS PHOCOS MPPT ===")
print(f"Registros disponibles: {list(mppt_phocos.keys())}")

direccion = input("\nIngrese la dirección hexadecimal a consultar (ej. 0x10): ").strip()

for intento in range(1):
    
    registro = mppt_phocos.get(direccion)

    if registro is not None:
        print(f"\n[ÉXITO] Especificaciones para el registro [{direccion}]:")
        for clave, valor in registro.items():
            print(f"  > {clave.capitalize()}: {valor}")
    else:
        print(f"\n[ERROR] La dirección '{direccion}' no existe en el mapa de memoria.")
        print("El programa finalizará de forma segura para evitar desbordamientos.")

print("\n--- Fin del programa ---")
