
import random

def mostrarMatriz(matriz):
    print("\n==== MATRIZ ====:\n")

    for fila in matriz:
        for elemento in fila:
            print(elemento, end="\t")
        print()


def contarMultiplos(arreglo):
    
    if len(arreglo) == 1:
        numero = arreglo[0]

        if numero % 5 == 0 or numero % 7 == 0:
            return 1
        else:
            return 0

    mitad = len(arreglo) // 2

    izquierda = arreglo[:mitad]
    derecha = arreglo[mitad:]

    conteo_izquierda = contarMultiplos(izquierda)
    conteo_derecha = contarMultiplos(derecha)

    return conteo_izquierda + conteo_derecha


n = int(input("Ingrese el tamaño de la matriz cuadrada N x N: "))

matriz = []

for i in range(n):
    fila = []

    for j in range(n):
        numero = random.randint(99, 999)
        fila.append(numero)

    matriz.append(fila)

mostrarMatriz(matriz)

arreglo_total = []

for fila in matriz:
    for elemento in fila:
        arreglo_total.append(elemento)

cantidad = contarMultiplos(arreglo_total)

print("\nCantidad de números múltiplos de 5 o 7:", cantidad)