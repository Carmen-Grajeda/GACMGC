# Ejercicio 3
# CMGC

print("\n--- Ejercicio 1: Registro de Asistencia ---")

# Pedimo la cantidad de empleados
total_empleados = int(input(" Ingrese el numero de empleados a registrar: "))

# Inicializamos el contador
contador = 0

# Lista para almacenar los nombres
asistentes = []

# Inicia el bucle while
while contador < total_empleados:
    # Solicitamos el nombre
    nombre = input(f" Ingrese el nombre del empleado #{contador + 1}: ")

    # Agregamos a la lista
    asistentes.append(nombre)

    # Confirmacion de registro
    print(f"{nombre} ha sido registrado. ")

    # Incrementamos el contador
    contador += 1
# Mostramos los empleados registrados
print(" \n Listado completo: ")
for persona in asistentes:
    print("- " + persona)

















