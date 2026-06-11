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

 opc = int(input("Ingrese una opción(1-6): "))

 if opc == 1:
  nombre = input("Ingrese el nombre del estudiantes: ").strip()
  if nombre in estudiantes:
   print(f"El estudiante {nombre} ya existe.")
  else:
   estudiantes[nombre] = []
   print(f"Estudiante {nombre} agregado exitosamente.")
 elif opc == 2:
  if len(estudiantes) == 0:
   print("No hay estudiantes registrados. Agregue un estudiante primero.")
  else:
   nombre = input("Ingrese el nombre del estudiante: ").strip()
   if nombre not in estudiantes:
    print(f"El estudiante {nombre} no existe. Agregue el estudiante primero.")
   else:
    try:
     nota = float(input("Ingrese la nota a agregar: "))
     if 0 <= nota <= 7.0:
      estudiantes[nombre].append(nota)
      print(f"Nota {nota} agregada al estudiante {nombre}.")
     else:
      print("La nota debe estar entre 0 y 7.0.")
    except ValueError:
     print("Entrada inválida. Por favor ingrese un número para la nota.")
 elif opc == 3:
  if len(estudiantes) == 0:
   print("No hay estudiantes registrados")
  else:
   print("Estudiantes registrados:")
   contador = 1
   for nombre in estudiantes:
    cantidad_notas = len(estudiantes[nombre])
    print(f"{contador}. {nombre} - {cantidad_notas} nota(s)")
    contador += 1
 elif opc == 4:
  if len(estudiantes) == 0:
    print("No hay estudiantes registrados")
  else:
   nombre_4 = input("Ingres el nombre del estudiante a mostrar su promedio: ").strip()
   if nombre_4 not in estudiantes:
    print(f"El estudiante {nombre_4} no existe.")
   else:
    notas_4 = estudiantes[nombre_4]
    if len(notas_4) == 0:
     print(f"El estudiante {nombre_4} no tiene notas registradas.")
    else:
     promedio_4 = sum(notas_4) / len(notas_4)
     print(f"El promedio del estudiante {nombre_4} es: {promedio_4:.2f}")
 elif opc == 5:
  if len(estudiantes) == 0:
    print("No hay estudiantes registrados")
  else:
   print("Promedios de los estudiantes:")
   for nombre in estudiantes:
    notas_5 = estudiantes[nombre]

    if len(notas_5) == 0:
     print(f"{nombre} - No tiene notas registradas.")
    else:
     mejor_estudiante = ""
     peor_estudiante = ""
     mejor_promedio = -1
     peor_promedio = 8
     suma = 0
     for nota in notas_5:
      suma += nota
      promedio_5 = suma / len(notas_5)
     print(f"{nombre} - Promedio: {promedio_5:.2f}")
     print(f"Notas: {notas_5}")

     if promedio_5 > mejor_promedio:
      mejor_promedio = promedio_5
      mejor_estudiante = nombre

     if promedio_5 < peor_promedio:
      peor_promedio = promedio_5
      peor_estudiante = nombre

    print(f"Mejor estudiante: {mejor_estudiante} con promedio {mejor_promedio:.2f}")
    print(f"Peor estudiante: {peor_estudiante} con promedio {peor_promedio:.2f}")
 else:
  print("SALIENDO DEL PROGRAMA. . .")
  break