"""
====================================================
 PROBLEMA 5 - HORAS TRABAJADAS POR RECURSO
 Creado por: Liseth Andrade Sanchez
 Código: 213022_648
 Fecha: Mayo 2026
====================================================

Descripción:
Programa que registra las horas trabajadas
por 4 recursos durante la semana utilizando
una matriz en Python.

El sistema:
1. Guarda horas trabajadas de lunes a viernes.
2. Calcula el total semanal por recurso.
3. Clasifica la jornada:
   - "Sobretiempo" si supera 40 horas.
   - "Horario Estándar" si es igual o menor.
4. Muestra resultados finales.
"""

# Lista de días
dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]

# Matriz con recursos y horas trabajadas
matriz = []

# Función para calcular total y clasificación
def calcular_jornada(horas):

    total = sum(horas)

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"

    return total, clasificacion


print("======================================")
print(" SISTEMA DE HORAS TRABAJADAS")
print(" Creado por Liseth Andrade Sanchez")
print("======================================")

# Registrar información de 4 recursos
for i in range(4):

    print(f"\nRecurso {i + 1}")

    nombre = input("Ingrese el nombre del recurso: ")

    horas_semana = []

    # Registrar horas por día
    for dia in dias:

        while True:

            try:
                horas = float(input(f"Horas trabajadas el {dia}: "))

                if horas < 0:
                    print("Las horas no pueden ser negativas.")
                else:
                    horas_semana.append(horas)
                    break

            except ValueError:
                print("Error: Ingrese un valor numérico.")

    # Guardar datos en la matriz
    matriz.append([nombre] + horas_semana)

# Mostrar resultados
print("\n======================================")
print(" REPORTE SEMANAL")
print("======================================")

for recurso in matriz:

    nombre = recurso[0]
    horas = recurso[1:]

    total, clasificacion = calcular_jornada(horas)

    print("\nRecurso:", nombre)
    print("Horas trabajadas:", horas)
    print("Total semanal:", total)
    print("Clasificación:", clasificacion)

print("\n======================================")
print(" FIN DEL PROGRAMA")
print("======================================")

input("\nPresione Enter para salir...")
