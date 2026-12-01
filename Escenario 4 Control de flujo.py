# ESCENARIO 4: Control de Flujo en Destiladora de Bioetanol
# Codigo refactorizado: indentacion corregida, variable
# inicializada y estructura condicional unificada

caudal = 10.0  # Valor inicial de referencia (L/min)

for ciclo in range(50):
    if caudal > 25:
        print("VALIDACION: Lote descartado por turbulencia")
        break
    elif caudal < 12:
        print("Ajuste: Abriendo electrovalvula de entrada")
        caudal += 1.5
    elif caudal >= 12 and caudal <= 18:
        print("Ajuste: Caudal de destilacion en zona optima")
        caudal += 0.1
    else:
        print("Ajuste: Cerrando compuerta por exceso de flujo")
        caudal -= 2.0

print(f"Caudal final tras {ciclo + 1} ciclos: {caudal:.2f} L/min")
