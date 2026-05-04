# Ejercicio 34
#  CMGC

# Mostramos un titulo descriptivo
print(" \n EJERCICIO3: Simulacion de Logs de Error ---")

# Solicitamos al ususario cuantos errores desea simular
# Utilizamos input() para capturar el dato y lo convertimos a entero con int()
errores = int(input(" ¿Cunatos errores desea simular?: "))

# Iniciamos un bucle for que se repetira desde 1 hasta ell numero ingresado por el usuario
# range(1, errrores + 1) genera una secuencia delñ 1 al numero indicado (inclusive)
for i in range(1, errores + 1):
    # En cada iteracion se imprime un mensaje de error simulado con el numero de error
    # Utilizamos f-String para insertar dinamicamente el valor de 'i' en el texto
    print(f"[ERROR {i}] Fallo detectado en el sistema de base de datos. ")
