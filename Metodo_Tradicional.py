import time
import sys
# Aumentamos el límite a 10000 dígitos
sys.set_int_max_str_digits(10000)

def multiplicacion_tradicional(a, b):
    # Convertimos los números a texto
    a, b = str(a), str(b)

    # Los pasamos a listas de dígitos invertidos (unidad primero)
    da = [int(x) for x in a[::-1]]
    db = [int(x) for x in b[::-1]]

    # Creamos una lista para guardar los resultados parciales
    res = [0] * (len(da) + len(db))

    # Multiplicamos cada dígito de 'a' con cada dígito de 'b'
    for i in range(len(da)):
        for j in range(len(db)):
            res[i + j] += da[i] * db[j]

    # Ajustamos los acarreos (ej: 15 -> ponemos 5 y llevamos 1)
    for k in range(len(res)):
        if res[k] >= 10:
            res[k + 1] += res[k] // 10
            res[k] = res[k] % 10

    # Quitamos ceros sobrantes al final
    while len(res) > 1 and res[-1] == 0:
        res.pop()

    # Damos la vuelta y formamos el número final
    return int("".join(str(x) for x in res[::-1]))


# ---------------- PROGRAMA PRINCIPAL ----------------

# Pedir los números al usuario
a = int(input("Ingresa el primer número: "))
b = int(input("Ingresa el segundo número: "))

# Medir tiempo de ejecución
inicio = time.time()
resultado = multiplicacion_tradicional(a, b)
fin = time.time()

# Mostrar resultado y tiempo
print(f"\nEl resultado de {a} x {b} = {resultado}")
print(f"Tiempo de ejecución: {fin - inicio:.6f} segundos")
