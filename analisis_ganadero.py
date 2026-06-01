# Proyecto BovInsight – Automatización para el análisis de datos ganaderos
# Autor: Sara Quirame Montoya
# Descripción: Este script lee un archivo CSV con datos ganaderos,
# calcula estadísticas básicas y genera reportes automáticos en la carpeta "salidas".

import pandas as pd
import os

# Paso 1: Leer el archivo CSV
# Asegúrate de que el archivo "datos.csv" esté en la misma carpeta que este script.
datos = pd.read_csv("datos.csv")

# Paso 2: Crear carpeta de salidas si no existe
if not os.path.exists("salidas"):
    os.makedirs("salidas")

# Paso 3: Calcular estadísticas básicas
promedio_peso = datos["Peso"].mean()
peso_minimo = datos["Peso"].min()
peso_maximo = datos["Peso"].max()
produccion_promedio = datos["Produccion"].mean()

# Paso 4: Generar reporte de texto
with open("salidas/reporte.txt", "w") as f:
    f.write("=== Reporte BovInsight ===\n")
    f.write(f"Promedio de peso: {promedio_peso:.2f} kg\n")
    f.write(f"Peso mínimo: {peso_minimo:.2f} kg\n")
    f.write(f"Peso máximo: {peso_maximo:.2f} kg\n")
    f.write(f"Producción promedio de leche: {produccion_promedio:.2f} litros\n")

# Paso 5: Guardar resumen numérico en CSV
resumen = {
    "Promedio_Peso": promedio_peso,
    "Peso_Minimo": peso_minimo,
    "Peso_Maximo": peso_maximo,
    "Produccion_Promedio": produccion_promedio
}
pd.DataFrame([resumen]).to_csv("salidas/resumen.csv", index=False)

# Paso 6: Guardar alertas en CSV
# Filtra los animales que tienen "Sí" en la columna Alertas
alertas = datos[datos["Alertas"] == "Sí"]
alertas.to_csv("salidas/alertas.csv", index=False)

# Paso 7: Mensaje final en consola
print("✅ Análisis completado. Archivos generados en carpeta 'salidas'.")

