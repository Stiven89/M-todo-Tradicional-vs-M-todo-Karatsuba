import random
import sys
# Aumentamos el límite a 10000 dígitos
sys.set_int_max_str_digits(10000)

def generar_numero(digitos):
    # Generar número aleatorio con 'digitos' cifras
    if digitos <= 0:
        return None
    # El primer dígito no puede ser 0
    primero = str(random.randint(1, 9))
    resto = "".join(str(random.randint(0, 9)) for _ in range(digitos - 1))
    return primero + resto

while True:
    digitos = int(input("Ingrese la cantidad de dígitos para los números a generar (0 o negativo para salir): "))
    if digitos <= 0:
        break
    numero1 = generar_numero(digitos)
    numero2 = generar_numero(digitos)
    print("Número 1:", numero1)
    print("Número 2:", numero2)
