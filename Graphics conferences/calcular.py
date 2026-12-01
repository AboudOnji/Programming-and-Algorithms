# Zona local
def calcular_promedio(resultados):
    suma = 0
    for nota in resultados:
        suma += nota
    promedio = suma / len(resultados)
    return promedio


# Zona global

estudiante1 = [10,9,10]
estudiante2 = 4

prom1 = calcular_promedio(estudiante1)
prom2 = calcular_promedio(estudiante2)

print(f"El promedio del Estudiante 1 es: {prom1:.2f}")
print(f"El promedio del Estudiante 2 es: {prom2:.2f}")