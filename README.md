# Guía de Defensa: Proyecto 1 - Relaciones de Recurrencia

Este documento sirve como base técnica para la explicación y defensa del proyecto ante el catedrático. Está diseñado para ser estudiado por los 6 integrantes del equipo.

---

## 1. Metodología: ¿Por qué contamos operaciones?

Es vital explicar que el equipo no midió **tiempo de reloj** (segundos), sino **operaciones básicas**. 

*   **Independencia del Hardware:** El tiempo varía según el procesador o la memoria; el conteo de operaciones es absoluto y matemático.
*   **La Prueba del Cociente:** Basándonos en la definición de Notación Big-O ($f(n) \leq c \cdot g(n)$), si un algoritmo es realmente $O(g(n))$, al dividir `operaciones reales / función teórica`, el resultado debe estabilizarse en una **constante ($c$)**.
*   **Conclusión:** Si la última columna de nuestras tablas tiende a un número fijo, la evidencia numérica es irrefutable.

---

## 2. Bloque 1: Divide y Vencerás

### 1. Búsqueda Binaria ($O(\log n)$)
*   **Lógica:** El problema se reduce a la mitad (`n/2`) en cada llamada. Solo se realiza una comparación (operación básica) por nivel.
*   **Recurrencia:** $f(n) = f(n/2) + 1$.
*   **Resolución:** Se usa el **Teorema Maestro** (Caso 2) o **Iteración**. Como $a=1$ (una llamada), el crecimiento es logarítmico puro.
*   **Evidencia:** El cociente tiende a **1**, lo que confirma que las operaciones crecen al mismo ritmo que $\log_2(n)$.

### 3. Merge Sort ($O(n \log n)$)
*   **Lógica:** Divide el arreglo en dos (`2T(n/2)`) y luego realiza una mezcla (merge) que recorre todos los elementos del nivel actual (`+n`).
*   **Recurrencia:** $M(n) = 2M(n/2) + n$.
*   **Resolución:** Teorema Maestro (Caso 2). Como el trabajo extra es lineal y coincide con el número de subproblemas, se multiplica el factor lineal por el logarítmico.
*   **Evidencia:** El cociente es exactamente **1.0000**.

---

## 3. Bloque 2: Polinomiales (Sumatorias)

### 2. Suma Recursiva ($O(n)$)
*   **Lógica:** Una llamada que resta 1 al problema (`n-1`) y hace una operación simple.
*   **Recurrencia:** $f(n) = f(n-1) + 1$.
*   **Resolución:** Ecuación característica lineal de orden 1. La raíz es $r=1$, resultando en un polinomio de grado 1.

### 4, 5 y 6. Potencias ($O(n^2), O(n^3), O(n^{10})$)
*   **Lógica:** Se reduce el problema en 1, pero el trabajo realizado en ese paso es una potencia de grado $k-1$.
    *   $O(n^2)$ hace un trabajo de $n$.
    *   $O(n^3)$ hace un trabajo de $n^2$.
    *   $O(n^{10})$ hace un trabajo de $n^9$.
*   **Matemática:** Se explica mediante **Sumatorias de Potencias** (Fórmula de Faulhaber). La suma de una potencia de grado $k$ siempre resulta en un polinomio de grado $k+1$.
*   **Evidencia Clave:**
    *   En $n^2$, el cociente tiende a **0.5** (porque $\sum i \approx n^2/2$).
    *   En $n^3$, el cociente tiende a **0.33** (porque $\sum i^2 \approx n^3/3$).
    *   En $n^{10}$, el cociente tiende a **0.1** (porque $\sum i^9 \approx n^{10}/10$).

---

## 4. Bloque 3: Exponencial y Factorial

### 7. Permutaciones ($O(n!)$)
*   **Lógica:** Para generar permutaciones, cada llamada de nivel $n$ dispara $n$ llamadas de nivel $n-1$. El árbol se ramifica de forma masiva.
*   **Recurrencia:** $B(n) = n \cdot B(n-1) + 1$.
*   **Resolución:** Se resuelve por **Iteración** (no por ecuación característica, ya que los coeficientes no son constantes).
*   **Curiosidad Matemática:** El cociente tiende a **2.7182... ($e$)**. Esto ocurre porque el número total de nodos en este árbol es una serie que converge a $e \cdot n!$.

### 8. Torres de Hanoi ($O(2^n)$)
*   **Lógica:** Para mover $n$ discos, hay que mover el bloque de $n-1$ dos veces. La duplicación del esfuerzo genera el crecimiento exponencial.
*   **Recurrencia:** $H(n) = 2H(n-1) + c$.
*   **Resolución:** Ecuación característica $r-2=0 \rightarrow r=2$. La solución es de tipo $c \cdot 2^n$.
*   **Evidencia:** El cociente es exactamente **2**, demostrando que el algoritmo hace el doble de operaciones que el valor teórico base.

---

## 5. Detalles de Implementación (Python)

Si el profesor pregunta por detalles técnicos del código:

1.  **`sys.setrecursionlimit`:** Python limita la recursión a 1,000 llamadas. Lo subimos a 1,000,000 para poder probar $n$ grandes en algoritmos lineales y cuadráticos.
2.  **`threading.stack_size`:** Una recursión profunda puede agotar la memoria de la pila (Stack). Usamos hilos con una pila de 256MB para garantizar que el programa no colapse (Segfault).
3.  **Conteo de Operaciones:** Usamos una lista mutable `ops = [0]` pasada por referencia para que todas las llamadas recursivas incrementen el mismo contador global.

---

## 6. Posibles Preguntas del Profesor

*   **P: ¿Por qué para $n^{10}$ solo llegaron a $n=6$?**
    *   *R: Porque $6^{10}$ ya son más de 60 millones de operaciones. Un $n=10$ llevaría a 10 mil millones de operaciones, lo que excedería el tiempo de ejecución razonable para la prueba.*
*   **P: ¿Qué significa que un algoritmo sea $\Theta(g(n))$?**
    *   *R: Significa que la función teórica es un límite tanto superior como inferior; es decir, que nuestro algoritmo se comporta exactamente como la función teórica, lo cual confirmamos con la columna del cociente estable.*
*   **P: ¿Cuál es el peor de todos estos algoritmos?**
    *   *R: El Factorial $O(n!)$, ya que crece incluso más rápido que el exponencial $O(2^n)$ después de valores muy pequeños de $n$.*
