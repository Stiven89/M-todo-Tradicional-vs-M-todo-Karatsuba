import time
import sys
# Aumentamos el límite a 10000 dígitos
sys.set_int_max_str_digits(10000)

def karatsuba(x, y):
    """
    Multiplicación de enteros usando el algoritmo de Karatsuba.
    Se implementa de forma recursiva siguiendo la fórmula:
    
    X * Y = Z2 * 10^n + Z1 * 10^(n/2) + Z0
    """

    # Caso base: si alguno es menor a 10, se multiplica directo
    if x < 10 or y < 10:
        return x * y

    # Número máximo de dígitos
    n = max(len(str(x)), len(str(y)))
    mitad = n // 2

    # Dividir números en mitades
    # X = X1 * 10^m + X0
    # Y = Y1 * 10^m + Y0
    X1, X0 = divmod(x, 10**mitad)
    Y1, Y0 = divmod(y, 10**mitad)

    # --- Fórmulas ---
    Z0 = karatsuba(X0, Y0)
    Z2 = karatsuba(X1, Y1)
    Zsuma = karatsuba(X1 + X0, Y1 + Y0)
    Z1 = Zsuma - Z2 - Z0

    # Reconstrucción final
    return (Z2 * 10**(2*mitad)) + (Z1 * 10**mitad) + Z0


# ---------------- PROGRAMA PRINCIPAL ----------------

a = int(input("Ingresa el primer número: "))
b = int(input("Ingresa el segundo número: "))

# Tiempo inicial
inicio = time.time()
resultado = karatsuba(a, b)
# Tiempo final5
fin = time.time()

print(f"\nEl resultado de {a} x {b} = {resultado}")
print(f"Tiempo de ejecución: {fin - inicio:.6f} segundos")
