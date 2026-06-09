numeros_mayor_menor = []

for k in range(8):
    numeros = int(input(f"Ingrese el número {k+1}: "))
    numeros_mayor_menor.append(numeros)
 

maximo = numeros_mayor_menor[0]
minimo = numeros_mayor_menor[0]

for k in numeros_mayor_menor:
    if k > maximo:
        maximo = k

for k in numeros_mayor_menor:
    if k < minimo:
        minimo = k        

print(f"El número mayor es: {maximo}")
print(f"El número menor es: {minimo}")