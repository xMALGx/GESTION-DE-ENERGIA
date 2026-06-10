# SISTEMA DE GESTION DE ENERGIA

# CONSUMO ELECTRICO POR AREAS

#La universidad de carabobo quiere saber que facultades estan consumiendo mas energia
#Vas a registrar el nombre de la facultad y su consumo en kilovatios-hora(kWh).

#Empezamos a preparar el esenario.

facultades = []
consumo = []

print("-----PROGRAMA ENERGETICO DE LA UNIVERSIDAD DE CARABOBO-----")
print("            ->Escribe 'salir' si terminaste<-               ")

while True:
    nombre_de_la_facultad = input("Ingrese el nombre de la facultad: ").lower().strip()
    if nombre_de_la_facultad == "salir":
        break

    consumo_energetico = float(input(f"Ingrese la cantidad de consumo de la facultad {nombre_de_la_facultad} en kWh: "))
    
    facultades.append(nombre_de_la_facultad)
    consumo.append(consumo_energetico)

print("-" * 50)
print("-----REPORTE GENERAL DEL CONSUMO-----")
print("-" * 50)

#LOGICA DEL PROGRAMA

for i in range(len(facultades)):
    if consumo[i] > 5000:
        mensaje = "[ALTO CONSUMO]"
    
    elif consumo[i] >= 2000:
        mensaje = "[CONSUMO NORMAL]"
    else: 
        mensaje = "[AHORRO ENERGETICO]"
    #Aqui imprimimos el reporte dando (valor a la i ).
    #colocamos i+1 para que empieze desde el numero 1 y no del 0.
    print(f"{i+1}. {facultades[i].capitalize()}: {consumo[i]} kWh {mensaje}")

print("-" * 50)
if len(consumo) > 0:
    total = sum(consumo)
    promedio = total / len(consumo)
    print(f"CONSUMO TOTAL DE LA UNIVERSIDAD DE CARABOBO UC: {total:.2f}kWh ")
    print(f"PROMEDIO POR FACULTAD: {promedio:.2f}kWh")
else:
    print("FACULTAD NO ENCONTRADA. INTENTA DE NUEVO")
    
