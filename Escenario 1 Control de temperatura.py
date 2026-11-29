# Escenario 1: Control de Temperatura en Autoclave de Alimentos
# Sensor MAX31855 - Lógica de control

sistema_activo = True
temperatura = 100

while sistema_activo:
    if temperatura > 135:
        print("ALERTA CRÍTICA: Parada de emergencia")
        sistema_activo = False

    elif temperatura < 115:
        print("Estado: Calentando autoclave")
        temperatura += 2  

    elif 115 <= temperatura <= 121:
        print("Estado: Fase estable de esterilización")
        temperatura += 1  

    else:  
        print("Estado: Enfriamiento activo")
        temperatura -= 3  


