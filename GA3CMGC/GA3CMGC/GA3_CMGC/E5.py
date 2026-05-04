# EJERCICIO 5
# CMGC

# Mostramos un titulo para identificar el propósito del programa en consola
print( "\n ---EJERCICIO 5: Puestos por Departamento (anidado) ---")
# Solicitamos al usuario la cantidad total de departamentos a ingresar
# input() devuelve una cadena, así que usamos int() para convertirlo a número entero
departamentos = int(input(" ¿Cuantos departamentos hay?: "))
# Creamos una lista vacia donde almacenaremos los nombres de los departamentos
nombres_departamentos = []
# Iniciamos un bucle for que se repite una vez por cada departamento
for i in range(departamentos):

    # Solicitamos el nombre del departamento actual
    # Mostramos el numero usando 1 + 1 (Porque range empiaza desde 0)
    nombre = input(f" Nombre del departamento #{i + 1}: ")

    # Agragamos el nombre del departamento a la lista creada anteriormente
    nombres_departamentos.append(nombre)

    # Solicitamos al usuario cuantos puestos hay dentro de este departamento
    puestos = int(input(f"¿Cuantos puestos tiene {nombre}?: "))

    # Mostramos un subtitulo antes de listar los puestos del departamento
    print(f"\nPuestos en {nombre}: ")