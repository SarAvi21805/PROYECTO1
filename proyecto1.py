from heapq import merge
import time


# Ejercicio 1 O(lg n) - Búsqueda Binaria
# Algoritmo: Buscar un elemento en una lista ordenada dividiendo el rango a la mitad en cada paso
def binary_search(arr, low, high, x):
    if high >= low:
        mid = (high + low) // 2
        if arr[mid] == x: return mid
        elif arr[mid] > x: return binary_search(arr, low, mid - 1, x)
        else: return binary_search(arr, mid + 1, high, x)
    return -1

# Ejercicio 2 O(n)  - Búsqueda Lineal (Recursiva)
# Algoritmo: Recorrer un arreglo un elemento a la vez
def linear_search(arr, n, i):
    if i >= n: return -1
    if arr[i] == "objetivo": return i
    return linear_search(arr, n, i + 1)

# Ejercicio 3 O(n*log n)  - Merge Sort
# Algoritmo: Dividir el arreglo en dos mitades y ordenarlas recursiamente y luego mezclarlas (proceso de mezcla tomando O(n))
def merge_sort(arr):
    if len(arr) <= 1: return arr
    mid = len(arr) // 2
    L = merge_sort(arr[:mid])
    R = merge_sort(arr[mid:])
    return merge(L, R) # merge es O(n)

# Ejercicio 4 O(n2)  - Bubble Sort (Recursivo)
# Algoritmo: Pasar por el arreglo n veces, comparando elementos adyacentes
def bubble_sort(arr, n):
    if n == 1: return
    for i in range(n-1): # O(n)
        if arr[i] > arr[i+1]:
            arr[i], arr[i+1] = arr[i+1], arr[i]
    bubble_sort(arr, n-1)

# Ejercicio 5 O(n3) - Multiplicación de Matrices (Naive) o Triple Bucle
def complejidad_n3(n):
    if n <= 0:
        return
    
    # Dos bucles anidados representan "n^2"
    for i in range(n):
        for j in range(n):
            _ = i * j  # Operación simple
            
    # Llamada recursiva: T(n-1)
    complejidad_n3(n - 1)

# Ejercicio 6 O(n10) - Dies bucles anidados
def complejidad_n10(n):
    if n <= 0:
        return
    
    # Trabajo de grado 9: O(n^9)
    for i in range(n**9):
        pass # Simulación de procesamiento
            
    # Llamada recursiva: T(n-1)
    complejidad_n10(n - 1)

# Ejercicio 7 O(n!)  - Permutaciones
# Algoritmo: Generar las permutaciones posibles de una cadena de texto
def permute(s, step=0):
    if step == len(s): print("".join(s))
    for i in range(step, len(s)):
        # Intercambio y llamada recursiva n veces
        permute(s_copy, step + 1)

# Ejercicio 8 O(2 a la n)  - Fibonacci (Recursivo simple)
# Algoritmo: Calcular Fibonacci llamando a los números anteriores
def fibo(n):
    if n <= 1: return n
    return fibo(n-1) + fibo(n-2)