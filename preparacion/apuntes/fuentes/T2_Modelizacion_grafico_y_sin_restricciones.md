# TEMA 2 — Modelización, resolución gráfica y optimización sin restricciones

Mismo formato que los apuntes del Tema 3. En el examen pasado, la **resolución gráfica** fue la pregunta 2 (1,25 puntos).

## 0. Qué hay en este tema y para qué sirve

1. **Modelizar**: pasar un enunciado en palabras a variables, función objetivo y restricciones. Se usa en todos los temas.
2. **Resolver gráficamente** problemas de 2 variables (lineales y no lineales). Da el óptimo **global** porque se ve toda la región.
3. **Optimización sin restricciones**: condiciones de óptimo (∇f = 0, hessiana) y dos métodos numéricos: **gradiente** y **Newton**.
4. Teoría corta: fases de la modelización, modelizador vs. solver.

---

## PARTE 1: MODELIZAR

### Fases de la modelización

1. Descripción del problema real y de los objetivos.
2. Definición de las **variables** (inequívoca, explícita: una por cada decisión).
3. Relaciones entre variables y datos.
4. Modelo matemático: restricciones y función objetivo.
5. Resolución, análisis y **validación** (¿tiene sentido el resultado?).
6. Predicción.

Vocabulario: variables **endógenas** (las que decide el modelo) y **exógenas** (los datos: constantes y parámetros). Las restricciones que afectan a una sola variable se llaman **cotas**. Si se mezclan magnitudes muy distintas, conviene **escalar** (si no: infactibilidades aparentes y algoritmo lento).

### Ejemplo principal: las pinturas, desde el enunciado

> Una empresa fabrica pintura de exteriores e interiores. Una tonelada de exteriores usa 6 t de materia prima A y 1 t de B; una de interiores, 4 t de A y 2 t de B. Hay 24 t de A y 6 t de B al día. La producción de interiores no puede superar a la de exteriores en más de 1 t. Beneficio: 5 mil € por t de exteriores y 4 mil € por t de interiores.

**Paso 1: variables (una por decisión, con unidades).**
x~1~ = toneladas diarias de exteriores; x~2~ = toneladas diarias de interiores.

**Paso 2: función objetivo.** máx 5x~1~ + 4x~2~ (miles de €).

**Paso 3: restricciones, una por frase del enunciado.**

| Frase | Restricción |
|---|---|
| "Hay 24 t de A" | 6x~1~ + 4x~2~ ≤ 24 |
| "Hay 6 t de B" | x~1~ + 2x~2~ ≤ 6 |
| "Interiores no supera a exteriores en más de 1" | x~2~ − x~1~ ≤ 1 |
| No se fabrica en negativo | x~1~, x~2~ ≥ 0 |

**Paso 4: validar.** Comprueba unidades (toneladas con toneladas) y que la solución tenga sentido (x = (3; 1,5), beneficio 21).

### Modelizador vs. solver

- **Modelizador**: traduce el modelo a algo que entiende el ordenador. Pyomo, PuLP (solo lineal), OR-Tools, GAMS, AIMMS.
- **Solver**: aplica el algoritmo. Gurobi, CPLEX, CBC (entera mixta), GLPK (LP y MIP), IPOPT (no lineal).
- **Pyomo**: libre, en Python, separa modelo y solver y permite modelos abstractos (modelo separado de los datos).

---

## PARTE 2: RESOLUCIÓN GRÁFICA (pregunta 2 del examen)

### Ejemplo principal: examen del curso pasado

```
máx  2x - 3y
s.a.  x + 2y ≤ 40
      x +  y ≥ 5
     3x +  y ≤ 45
      x, y ≥ 0
```

### Paso 1: cada restricción se pasa a recta y se calculan sus cortes con los ejes

Se pone "=" y se hace x = 0 y luego y = 0:

| Recta | Si x = 0 | Si y = 0 |
|---|---|---|
| x + 2y = 40 | (0, 20) | (40, 0) |
| x + y = 5 | (0, 5) | (5, 0) |
| 3x + y = 45 | (0, 45) | (15, 0) |

### Paso 2: decidir el lado de cada recta (semiplano)

Se prueba un punto que no esté en la recta, normalmente el (0, 0):

- x + 2y ≤ 40: 0 ≤ 40 ✓ → la región está del lado del origen.
- x + y ≥ 5: 0 ≥ 5 ✗ → la región está del lado **contrario** al origen.
- 3x + y ≤ 45: 0 ≤ 45 ✓ → del lado del origen.

### Paso 3: dibujar y calcular TODOS los vértices

Los vértices son los cortes entre rectas que quedan en la frontera de la región. Los que no salen de los ejes se calculan resolviendo el sistema 2×2:

- x + 2y = 40 y 3x + y = 45: de la primera, x = 40 − 2y; sustituyendo, 120 − 6y + y = 45, luego **y = 15, x = 10**.

Vértices: **(5, 0), (15, 0), (10, 15), (0, 20), (0, 5)** (un pentágono).

```
 y
20 *(0,20)
   |  \..
   |    \....
15 |       ....*(10,15)
   |   región    |
   |   factible   \
 5 *(0,5)          \
   |  \             \
 0 +----*(5,0)-------*(15,0)---- x
```

### Paso 4: evaluar la función objetivo en cada vértice

| Vértice | (5, 0) | (15, 0) | (10, 15) | (0, 20) | (0, 5) |
|---|---|---|---|---|---|
| f = 2x − 3y | 10 | **30** | −25 | −60 | −15 |

### Paso 5: conclusión

**Máximo f = 30 en (15, 0)**, único (no hay empate entre vértices adyacentes).

Para dibujarlo: el gradiente (2, −3) indica hacia dónde crece f. Se desplazan las rectas de nivel 2x − 3y = k en esa dirección y el último punto de la región que tocan es (15, 0).

### Los cuatro finales posibles

| Lo que ves | Conclusión |
|---|---|
| Un vértice gana | Óptimo único |
| Dos vértices **adyacentes** empatan | Infinitos óptimos: todo el lado entre ellos |
| Región no acotada en la dirección en que mejora f | Problema **no acotado** |
| Las restricciones no tienen ningún punto en común | Problema **infactible** |

Ojo con las regiones **no acotadas**: evaluar los vértices no basta. Hay que comprobar que f no mejora sin límite a lo largo de alguna dirección de la región.

### Gráfico no lineal: Boletín ModRes 12

```
máx  -(x-3)² - (y-2)²
s.a. x² + y² ≤ 5,   x + y ≤ 3,   x, y ≥ 0
```

**Paso 1: ¿qué son las curvas de nivel?** −(x−3)^2^ − (y−2)^2^ = k son **circunferencias** centradas en (3, 2). Maximizar equivale a buscar el punto de la región **más cercano a (3, 2)**.

**Paso 2: ¿el centro es factible?** 9 + 4 = 13 > 5 y 3 + 2 = 5 > 3. No: el óptimo está en la frontera.

**Paso 3: proyectar el centro sobre la frontera.** Sobre la recta x + y = 3, el punto más cercano a (3, 2) es (3, 2) − ((3+2−3)/2)·(1, 1) = **(2, 1)**. Es factible: 4 + 1 = 5 ≤ 5 (está justo en la circunferencia también).

**Paso 4: conclusión.** **(2, 1) es el máximo global**, con valor −1 − 1 = **−2**. El problema es convexo (se maximiza una cóncava sobre un convexo), así que no hay otros máximos locales: (1, 2), con valor −4 − 0 = −4, no es ni global ni local.

---

## PARTE 3: SIN RESTRICCIONES

### Condiciones de óptimo (mín f(x), x ∈ ℝ^n^)

| Condición | Qué dice | Tipo |
|---|---|---|
| 1.^er^ orden | Si x̄ es mínimo local, ∇f(x̄) = 0 | **Necesaria** |
| 2.º orden | Si ∇f(x̄) = 0 y la hessiana H(x̄) es **definida positiva**, x̄ es mínimo local | **Suficiente** |

- Para un máximo, la hessiana tiene que ser **definida negativa**.
- ∇f = 0 no basta: f(x) = x^3^ en x = 0 tiene derivada 0 y es un punto de inflexión.
- Si f es convexa, ∇f = 0 ya garantiza mínimo **global**.

### Método del gradiente (para minimizar, dirección −∇f)

1. Elegir un punto inicial x y una tolerancia ε.
2. Calcular g = ∇f(x). Si todas las componentes son |g~j~| ≤ ε, **parar**.
3. Escribir φ(t) = f(x − t·g) y buscar el t* ≥ 0 que la **minimiza** (derivar e igualar a 0).
4. Nuevo punto: x ← x − t*·g. Volver al paso 2.

(Las transparencias lo escriben para **maximizar**: dirección +∇f y se maximiza en t. Es lo mismo cambiando el signo.)

**Truco para funciones cuadráticas** f(x) = ½x^T^Qx + q^T^x (Q es la hessiana): el paso exacto es

t* = (g^T^g) / (g^T^Qg)

### Ejemplo principal: Boletín ModRes 13

Minimizar f(x) = x~1~ + 3x~2~^2^ − 4x~1~x~2~ + 4x~1~^2^ desde x = (7, 9), 3 iteraciones.

**Paso 0: gradiente y hessiana.**

- ∇f = (1 − 4x~2~ + 8x~1~, 6x~2~ − 4x~1~)
- Q = H = [[8, −4], [−4, 6]]: 8 > 0 y 48 − 16 = 32 > 0 ⇒ definida positiva ⇒ estrictamente convexa.

**Iteración 1.**

1. g = ∇f(7, 9) = (1 − 36 + 56, 54 − 28) = **(21, 26)**.
2. g^T^g = 441 + 676 = 1117.
3. Qg = (8·21 − 4·26, −4·21 + 6·26) = (64, 72); g^T^Qg = 21·64 + 26·72 = 3216.
4. t* = 1117/3216 ≈ **0,3473**.
5. x ← (7, 9) − 0,3473·(21, 26) ≈ **(−0,2938; −0,0305)**, con f ≈ 0,0185.

**Iteraciones 2 y 3** (mismo procedimiento):

| Iteración | g | t* | Nuevo x | f |
|---|---|---|---|---|
| 1 | (21, 26) | 0,3473 | (−0,2938; −0,0305) | 0,0185 |
| 2 | (−1,2289; 0,9925) | 0,0899 | (−0,1833; −0,1197) | −0,09369 |
| 3 | (0,0121; 0,0150) | 0,3473 | (−0,18756; −0,12495) | −0,093750 |

**Comprobación**: ∇f = 0 da el óptimo exacto (−3/16, −1/8) = (−0,1875; −0,125), con f* = −0,09375. Fíjate en el **zigzag**: cada dirección es perpendicular a la anterior.

### Método de Newton

- **Una variable**: x~nuevo~ = x − f′(x) / f″(x). Se para cuando |x~nuevo~ − x| ≤ ε.
- **Varias variables**: x~nuevo~ = x − H(x)^−1^ ∇f(x).
- Sale de optimizar la aproximación de Taylor de orden 2. Converge muy rápido cerca del óptimo, pero necesita la hessiana y que sea invertible (f″ ≠ 0).

### Ejemplo: Boletín ModRes 14

máx f(x) = 12x^2^ − 3x^4^ − 2x^6^ desde x~1~ = 1.

1. f′(x) = 24x − 12x^3^ − 12x^5^; f″(x) = 24 − 36x^2^ − 60x^4^.
2. En x~1~ = 1: f′(1) = 24 − 12 − 12 = 0, así que x~2~ = 1 − 0/f″(1) = 1.
3. |x~2~ − x~1~| = 0 ≤ ε: **para en la primera iteración** (con ε = 10^−5^ o 10^−6^).
4. f″(1) = 24 − 36 − 60 = −72 < 0 ⇒ **máximo local**, con f(1) = 7. Es máximo global (también lo es x = −1, por simetría): f′ = 12x(2 − x^2^ − x^4^) = 0 solo en x = 0 y x = ±1, y f(0) = 0.

Moraleja: si el punto inicial ya es estacionario, Newton no se mueve.

---

## Resumen para el examen

1. **Gráfico**: cortes con los ejes → semiplano con (0, 0) → todos los vértices (sistemas 2×2) → tabla de valores → conclusión (única / infinitas / no acotado / infactible).
2. **No lineal**: identifica las curvas de nivel (círculos ⇒ "punto más cercano a…") y busca la tangencia.
3. **Sin restricciones**: ∇f = 0 (necesaria) + hessiana definida positiva (suficiente para mínimo).
4. **Gradiente**: x ← x − t*∇f, con t* minimizando φ(t); en cuadráticas, t* = g^T^g / g^T^Qg.
5. **Newton**: x ← x − f′/f″ (o x − H^−1^∇f).
6. **Modelizar**: variables con unidades → objetivo → una restricción por frase → validar.

## Preguntas

**1. ¿Tengo que dibujar la recta de nivel o basta con la tabla de vértices?**

La tabla de vértices basta para justificar el óptimo en una región **acotada** (Proposición 2.4 del Tema 3: si hay óptimo, hay un vértice óptimo). Dibujar el gradiente y una recta de nivel suma claridad y sirve para detectar empates y regiones no acotadas.

**2. ¿Cómo sé si un vértice que he calculado pertenece de verdad a la región?**

Sustitúyelo en **todas** las restricciones. Si incumple alguna, no es vértice de la región (es un corte de rectas que cae fuera).

**3. ¿Por qué el método del gradiente hace zigzag?**

Con paso exacto, el nuevo gradiente es perpendicular a la dirección anterior: en el óptimo de φ(t) se cumple φ′(t*) = −∇f(x~nuevo~)^T^g = 0. Por eso avanza "en escalera".

**4. ¿Qué diferencia hay entre Pyomo e IPOPT?**

Pyomo es un **modelizador** (escribes el modelo en Python); IPOPT es un **solver** de optimización no lineal que lo resuelve.

**5. Si me piden si f puede valer un número concreto en la región (por ejemplo, x + 4y = 40), ¿cómo lo hago?**

Calcula el máximo y el mínimo de f en los vértices. Si el número está entre ambos, sí: la región es convexa y f continua, así que toma todos los valores intermedios.
