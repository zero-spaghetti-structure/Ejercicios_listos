# Ejercicio 1: agenda telefónica
agenda = {}

for x in range(3):
    nombre = input("Ingrese nombre: ").strip().title()
    telefono = int(input("Ingrese teléfono: "))
    agenda[nombre] = telefono

print("Agenda:")
for k in agenda:
    print(k,"->",agenda[k])

#Ejercicio 1: Alternativa.
agenda = []

for x in range(3):
    nombre = input("Ingrese nombre: ").strip().title()
    telefono = int(input("Ingrese teléfono: "))
    contacto = {
        "nombre": nombre,
        "telefono": telefono
    }
    agenda.append(contacto)

for c in agenda:
    print( c["nombre"],"->",c["telefono"] )
