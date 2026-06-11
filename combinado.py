estudiantes = {
    "Pedro": [5.0,6.0,4.5],
    "Ana": [7.0,6.0],
}
while True:

 print("""1. Agregar estudiante
2. Agregar nota
3. Mostrar estudiantes
4. Mostrar promedio de un estudiante
5. Mostrar todos los promedios
6. Salir""")

 opc = int(input("Ingrese una opción(1-7): "))

 if opc == 1:
  nombre = input("Ingrese el nombre del estudiantes: ").strip()
  if nombre in estudiantes:
   print(f"El estudiante {nombre} ya existe.")
  else:
   estudiantes[nombre] = []
   print(f"Estudiante {nombre} agregado exitosamente.")
 elif opc == 2:
  pass
 elif opc == 3:
  pass
 elif opc == 4:
  pass
 elif opc == 5:
  pass
else:
 print("SALIENDO DEL PROGRAMA. . .")
