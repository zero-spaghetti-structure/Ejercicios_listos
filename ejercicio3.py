
estudiantes = []

print("""1. Agregar estudiante
2. Buscar estudiante
3. Eliminar estudiante
4. Mostrar estudiantes
5. Salir""")

while True:
 opc = input("Ingrese una opción: ")
 if opc == 1:
      nombre = input("Ingrese el nombre del estudiante: ").strip().title()
      estudiantes.append(nombre)
      print(f"Estudiante {nombre} agregado.")
 elif opc == 2:
    nombre = input("Ingrese el nombre del estudiante a buscar: ").strip().title()
    if nombre in estudiantes:
        print(f"Estudiante {nombre} encontrado.")
    else:
        print(f"Estudiante {nombre} no encontrado.")
 elif opc == 3:
    if len(estudiantes) == 0:
       print("ERROR! La lista está vacia. No hay estudiantes para eliminar.")
    else:
       nombre = input("Ingrese el nombre del estudiante a eliminar: ").strip().title()
       if nombre in estudiantes:
          estudiantes.remove(nombre)
          print(f"Estudiante {nombre} borrado de la lista")
 elif opc == 4:
    if len(estudiantes) == 0:
       print("ERROE! La lista se encuentra vacia. Debe agregar estudiantes para solicitar esta opción")
    else:
       print("Lista de Estudiantes: ")
       for k in estudiantes:
          print(k)       
 else:
   print("Saliendo del programa...")
 break
