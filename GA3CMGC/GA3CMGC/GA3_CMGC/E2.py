# Ejercicio 2
# CMGC

# Mostramos un titulo para identificar el programa
print("\n --- PROGRAMA 2: Registro de Tareas ---")
# Solicitamos al usuario cuantas tareas quiere ingresar
# Usamos int() para conbertir la entrada de texto a numero entero
cantidad = int(input(" ¿Cuantas tareas deseas ingresar?: "))
# Creamos una lista vacia llamda 'tareas' para almacenar los nombres de las Tareas
tareas = []
# Iniciamos un bucle for que se repita desde 0 hasta (cantidad - 1)
for i in range(cantidad):
    # Mostramos el numero de taqrea que se va ingresar (usamos i + 1 para que empiece desde 1)
    # y solicitamos al usuario el nombre de la tare
    tarea = input(f"Ingrese la tarea #{i + 1}: ")

    # Agrefamos (append) la tarea a la lista de tareas
    tareas.append(tarea)

# Mostramos un mensaje indicando que vamos a iumprimir todas las tareas ingresadas
print(" \n Tareas registradas: ")

# Usamos otro bucle for para recorrer e imprimir las tareas ya guardadas en la lista
# len(tareas) devuelve la cantidada todal de tareas ingresadas
for i in range(len(tareas)):
    # Imprimimos la tarea con su numero correspondiente (i + 1) y el contenido de la tarea
    print(f" Trea {i +1 }: {tareas[i]}")