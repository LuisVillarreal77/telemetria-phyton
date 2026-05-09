# Listas para almacenar datos
temperaturas = []  #lista vacia
humedades = []  #lista vacia

#Abrir archivo de logs y lo guarda en la variable "archivo"
with open("telemetria.log", "r") as archivo:

    #Leer linea por linea
    for linea in archivo:

        # Eliminar espacios y saltos de linea
        linea = linea.strip()

        #Separar datos por coma
        datos = linea.split(",")

        #Extraer informacion
        timestamp = datos[0]
        temperatura = float(datos[1])
        huemdad = float(datos[2])

        #Guardar datos
        temperaturas.append(temperatura)
        humedades.append(huemdad)

#CALCULOS DE TEMPERATURAS

prom_temp = sum(temperaturas) / len(temperaturas) 
max_temp = max(temperaturas)
min_temp = min(temperaturas)

#CALCULOS HUMEDAD

prom_hum = sum(humedades) / len(humedades)
max_hum = max(humedades)
min_hum = min(humedades)

# GENERAR REPORTE
reporte = f"""
======== REPORTE DE TELEMETRIA ==========

Cantidad de registros: {len(temperaturas)}

---------TEMPERATURA--------
Promedio: {prom_temp:.2f} °C
Máxima: {max_temp:.2f} °C
Mínima: {min_temp:.2f} °C

---------HUMEDAD-----------
Promedio: {prom_hum:.2f} %
Máxima: {max_hum:.2f} %
Mínima: {min_hum:.2f} %

=========================================
 """

#Mostrar reporte en pantalla
print(reporte)

#Guardar reporte en archivo
with open("reporte.txt", "w") as archivo_reporte:
    archivo_reporte.write(reporte)

    print("Reporte generado correctame.")
