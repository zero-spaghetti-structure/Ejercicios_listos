promedio = []

for k in range(5):
    numeros = float(input(f"Ingrese el número {k+1}: "))
    promedio.append(numeros)
    
    
    

suma_total = sum(promedio)
promedio = suma_total / len(promedio)
    
    
print(f"Listas: {numeros}")
print(f"Suma total: {suma_total}")
print(f"Promedio: {promedio}")