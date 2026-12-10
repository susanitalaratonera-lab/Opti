# TEMA 1 — Introducción: problemas de optimización y convexidad

Mismo formato que los apuntes del Tema 3: qué es, ejemplo principal resuelto paso a paso, resumen para el examen y preguntas.

## 0. Qué es un problema de optimización y para qué sirve este tema

Un problema de optimización es un par (F, c):

- **F** es el **conjunto factible** (los puntos que cumplen las restricciones).
- **c** es la **función de coste** (lo que queremos minimizar).

Se busca un x ∈ F con c(x) ≤ c(y) para todo y ∈ F. Eso es un **óptimo global**.

Un **óptimo local** solo tiene que ser el mejor "en su barrio": existe un ε > 0 tal que c(x̄) ≤ c(y) para todo y ∈ F a distancia menor que ε de x̄.

"Programación" aquí significa **planificación**, no código (el nombre viene de Dantzig, 1947).

**Para qué sirve este tema** (no tuvo pregunta propia en el examen pasado, pero es la base de todo):

1. En el **Tema 3**: los óptimos de un PL están en los **puntos extremos** (vértices) del poliedro.
2. En el **Tema 6**: si el problema es **convexo**, todo punto KKT es óptimo global, y todo óptimo local es global.
3. Preguntas cortas posibles: definir convexo / poliedro / politopo / punto extremo / función convexa, **demostrar que en programación convexa local ⇒ global**, clasificar un problema.

---

## Paso 1: los cuatro tipos de combinaciones

Dados unos puntos x^1^, …, x^k^, una combinación es λ~1~x^1^ + … + λ~k~x^k^. Según qué se pida a los λ:

| Combinación | Condición sobre los λ~i~ | Qué genera | Ejemplo |
|---|---|---|---|
| Lineal | ninguna | subespacio vectorial | ℝ^n^ |
| Afín | λ~1~ + … + λ~k~ = 1 | subespacio afín | una recta, un hiperplano |
| Cónica | todos λ~i~ ≥ 0 | cono convexo | un cuadrante |
| **Convexa** | λ~i~ ≥ 0 **y** suma = 1 | conjunto convexo | un segmento, un triángulo |

Truco para recordarlo: **convexa = afín + cónica** (las dos condiciones a la vez).

Ejemplo: con dos puntos x e y, las combinaciones convexas λx + (1−λ)y con λ ∈ [0, 1] son exactamente el **segmento** que los une.

---

## Paso 2: conjuntos convexos y poliedros

**Definiciones que hay que saber escribir:**

- **Conjunto convexo**: contiene toda combinación convexa de sus puntos. Gráficamente: el segmento entre dos puntos cualesquiera queda dentro.
- **La intersección de convexos es convexa.**
- **Envoltura convexa** conv(S): todas las combinaciones convexas de puntos de S (el "convexo más pequeño" que contiene a S).
- **Hiperplano**: H = {x : v^T^x = r} (v es el vector normal). **Semiespacio**: {x : v^T^x ≤ r}.
- **Poliedro**: intersección de un número **finito** de semiespacios, {x : Ax ≤ b}. Es convexo.
- **Politopo**: envoltura convexa de un número finito de puntos. **Poliedro acotado ⇔ politopo.**
- **Punto extremo** de un convexo S: no se puede escribir como combinación convexa *estricta* de dos puntos distintos de S. Es decir, si z = λx + (1−λ)y con λ ∈ (0, 1) y x, y ∈ S, entonces x = y = z. (Son los "vértices".)
- **Dirección** de S: un d ≠ 0 tal que, desde cualquier x ∈ S, el rayo x + λd (λ ≥ 0) no sale nunca de S. Solo existen si S no está acotado.

### Ejemplo principal: la región de las pinturas

```
6x1 + 4x2 ≤ 24    (A)
 x1 + 2x2 ≤ 6     (B)
-x1 +  x2 ≤ 1     (D)
 x1, x2 ≥ 0
```

Es un **poliedro** (5 semiespacios) y está acotado, así que también es un **politopo**.

**¿Cuáles son sus puntos extremos?** Se usa la caracterización de los apuntes:

> x̄ es punto extremo de {Ax ≤ b, x ≥ 0} ⇔ en x̄ se **saturan n restricciones linealmente independientes** (n = número de variables).

Aquí n = 2, así que buscamos puntos factibles donde se saturen 2 restricciones:

| Restricciones saturadas | Sistema | Punto | ¿Factible? |
|---|---|---|---|
| x~1~ = 0, x~2~ = 0 | — | (0, 0) | Sí → **extremo** |
| x~2~ = 0 y (A) | 6x~1~ = 24 | (4, 0) | Sí → **extremo** |
| (A) y (B) | 6x~1~+4x~2~=24, x~1~+2x~2~=6 | (3, 3/2) | Sí → **extremo** |
| (B) y (D) | x~1~+2x~2~=6, −x~1~+x~2~=1 | (4/3, 7/3) | Sí → **extremo** |
| (D) y x~1~ = 0 | x~2~ = 1 | (0, 1) | Sí → **extremo** |
| (A) y (D) | 6x~1~+4x~2~=24, −x~1~+x~2~=1 | (2, 3) | No: 2 + 6 = 8 > 6, incumple (B) |

**¿Y el punto (2, 1)?** No satura ninguna restricción (es interior), así que **no** es extremo. Se ve también con la definición: (2, 1) = ½(3, 3/2) + ½(1, 1/2), y los dos puntos son factibles y distintos. ✓

**Resultados de los apuntes** para S = {Ax ≤ b, x ≥ 0} no vacío:

1. Tiene al menos un punto extremo, y un número finito de ellos.
2. **Tiene direcciones extremas ⇔ no está acotado.**
3. **Teorema de Carathéodory (representación)**: todo punto de S es una combinación **convexa** de los puntos extremos **más** una combinación **cónica** de las direcciones extremas. (Es lo que se usa en el Tema 3 para demostrar que, si hay óptimo, hay un vértice óptimo.)

---

## Paso 3: funciones convexas

**Definición** (sobre un dominio S **convexo**): f es convexa si, para todo x, y ∈ S y λ ∈ (0, 1),

f(λx + (1−λ)y) ≤ λf(x) + (1−λ)f(y).

- Gráficamente: **la cuerda queda por encima de la gráfica**.
- **Estrictamente convexa**: con "<" si x ≠ y.
- **Cóncava**: −f es convexa.
- Convexa y cóncava a la vez ⇔ **afín** (ax + b).
- **Epigrafo**: epi(f) = {(x, y) : y ≥ f(x)}. f es convexa ⇔ su epigrafo es un conjunto convexo.
- El dominio importa: x^3^ no es convexa en ℝ, pero sí en [0, ∞).

### Receta: ¿es convexa esta función? (dos veces derivable)

1. Calcular la **hessiana** H (matriz de derivadas segundas).
2. Mirar sus **menores principales dominantes** (los determinantes de las esquinas superiores izquierdas 1×1, 2×2, …):
   - todos > 0 ⇒ **definida positiva** ⇒ estrictamente convexa;
   - para "semidefinida positiva" (convexa) hay que mirar **todos** los menores principales (no solo los dominantes) y que sean ≥ 0.
3. Si H no depende del punto (función cuadrática), basta mirarla una vez. Si depende, tiene que cumplirse en todo el dominio.

**Atajos:** la suma de convexas es convexa; una norma es convexa; una función afín es convexa y cóncava.

### Ejemplo: f(x, y) = x^2^ + y^2^ + xy

1. Derivadas: f~x~ = 2x + y, f~y~ = 2y + x.
2. Hessiana:

```
H = | 2  1 |
    | 1  2 |
```

3. Menores dominantes: 2 > 0 y 2·2 − 1·1 = 3 > 0 ⇒ **definida positiva** ⇒ f es **estrictamente convexa**.

### Ejemplo: f(x, y) = x^2^ − y^2^

H = diag(2, −2): el menor 2×2 vale −4 < 0. No es convexa ni cóncava (es una **silla**).

---

## Paso 4: clasificar un problema

De más general a más particular:

| Clase | Definición | Ventajas | Inconvenientes |
|---|---|---|---|
| **No lineal** | mín c(x), g~i~(x) ≤ 0, h~j~(x) = 0 | Muy general | Difícil; óptimos locales ≠ globales |
| **Convexa** | c y g~i~ **convexas**, h~j~ **afines** | Local ⇒ global; la combinación convexa de óptimos es óptimo | No sirven técnicas enumerativas |
| **Lineal** | todo afín | F es un poliedro; hay un nº finito de candidatos (vértices); algoritmos eficientes | Menos general |
| **Entera** | además x ∈ ℤ^n^ | Se puede enumerar | F **no es convexo**; NP-duro |

**Receta para clasificar** (escríbela en el examen antes de resolver):

1. ¿Todo es lineal? → **PL**. Si además hay variables enteras → **PLE**.
2. Si no: ¿la función objetivo (pasada a mín) es convexa? ¿Cada g~i~ ≤ 0 es convexa? ¿Cada igualdad es **afín**? → **convexo**.
3. Si falla algo → **no lineal no convexo**: KKT solo da candidatos.

**Ejemplo** (Boletín T6, problema 4): mín x^2^ + y^2^ + xy s.a. x + y = 50, x ≥ 0, y ≤ 10.

- Objetivo: estrictamente convexo (Paso 3).
- Restricciones: todas afines.
- ⇒ **Problema convexo** (no lineal). Todo óptimo local es global y, por ser estrictamente convexo, el óptimo es **único**.

**Contraejemplo**: {(x, y, z) : x^2^ − z = 2} **no es convexo**, porque la igualdad no es afín. Prueba: (1, 0, −1) y (−1, 0, −1) están en el conjunto, pero su punto medio (0, 0, −1) da 0 + 1 = 1 ≠ 2.

---

## Paso 5: los tres lemas de programación convexa (con demostración)

Son la pregunta de teoría más probable de este tema. Apréndelos en este orden, porque cada uno usa el anterior.

**Lema 1. El conjunto factible de un problema convexo es convexo.**

Sean x, y ∈ F y z = λx + (1−λ)y con λ ∈ [0, 1].

- Cada h~j~ es afín: h~j~(z) = λh~j~(x) + (1−λ)h~j~(y) = λ·0 + (1−λ)·0 = 0.
- Cada g~i~ es convexa: g~i~(z) ≤ λg~i~(x) + (1−λ)g~i~(y) ≤ 0.

Luego z ∈ F. ∎

**Lema 2. En un problema convexo, todo óptimo local es global.**

Por reducción al absurdo: sea x óptimo local pero no global. Entonces existe y ∈ F con c(y) < c(x).

- Por el Lema 1, z~λ~ = λx + (1−λ)y ∈ F.
- Por convexidad de c: c(z~λ~) ≤ λc(x) + (1−λ)c(y) < c(x) para todo λ ∈ [0, 1).
- Haciendo λ → 1, z~λ~ está tan cerca de x como queramos y tiene coste menor.

Esto contradice que x sea óptimo local. ∎

**Lema 3. La combinación convexa de dos óptimos globales es un óptimo global.**

Sean x, y óptimos (c(x) = c(y) = c*) y z = λx + (1−λ)y. Por el Lema 1, z es factible, y c(z) ≤ λc* + (1−λ)c* = c*. Como c* es el mínimo, c(z) = c*. ∎

(Consecuencia: en un problema convexo, el conjunto de óptimos es convexo. Por eso en PL, si hay dos vértices óptimos, todo el segmento entre ellos es óptimo.)

---

## Paso 6: algoritmos

Un **algoritmo** es un procedimiento paso a paso, con instrucciones inequívocas, que parte de unas condiciones iniciales y termina devolviendo el resultado (o una aproximación).

| Tipo | Qué garantiza | Ejemplo |
|---|---|---|
| **Exacto** | Devuelve un óptimo (global o local, según el algoritmo) | Símplex, B&B |
| **Aproximado (λ-aproximado)** | Mínimo: OPT ≤ c(x) ≤ λ·OPT (λ > 1). Máximo: λ·OPT ≤ c(x) ≤ OPT (λ < 1) | Algoritmos con garantía para problemas NP-duros |
| **Heurístico** | Nada, pero es muy rápido | Genéticos, colonias de hormigas |

Proceso para resolver un problema real: problema real → análisis → modelo y algoritmo → implementación → verificación → validación y sensibilidad.

---

## Resumen para el examen

1. **Convexa = λ ≥ 0 y suma 1.** El conjunto convexo contiene los segmentos entre sus puntos.
2. **Poliedro** = intersección finita de semiespacios; **politopo** = envoltura convexa de puntos finitos; acotado ⇔ iguales.
3. **Punto extremo** de {Ax ≤ b, x ≥ 0}: se saturan **n** restricciones linealmente independientes.
4. **Función convexa**: hessiana semidefinida positiva; con menores dominantes > 0 es estrictamente convexa.
5. **Problema convexo**: objetivo convexo (al minimizar), g~i~ convexas, h~j~ **afines**.
6. **Lemas**: F convexo; local ⇒ global; combinación de óptimos es óptimo. Saber demostrarlos.
7. Entera ⇒ **no convexa** (región discreta).

## Preguntas

**1. ¿Por qué un problema entero no es convexo si todas las funciones son lineales?**

Porque el conjunto factible está formado por puntos enteros sueltos: el punto medio de dos puntos enteros no tiene por qué ser entero (por ejemplo, el de (0, 0) y (1, 0) es (0,5; 0)). Sin conjunto factible convexo no se pueden aplicar los lemas.

**2. Si una función tiene hessiana con un menor dominante igual a 0, ¿qué hago?**

Los menores dominantes no bastan: mira **todos** los menores principales (por ejemplo, los dos elementos de la diagonal y el determinante en el caso 2×2). Si todos son ≥ 0, es semidefinida positiva y la función es convexa (no estrictamente).

**3. Al maximizar, ¿qué tiene que ser cóncavo y qué convexo?**

Pasa a mínimo: máx f = −mín(−f). El problema es convexo si −f es convexa, es decir, si **f es cóncava**, y las restricciones g~i~ ≤ 0 son convexas con igualdades afines. Maximizar una función **convexa** no es un problema convexo (Boletín T6, problema 7).

**4. ¿Una restricción "≥" puede dar un conjunto convexo?**

Sí, pásala a "≤": g(x) ≥ b equivale a b − g(x) ≤ 0, y eso es convexo si b − g es convexa, es decir, si **g es cóncava**. Ejemplo: y − x^2^ ≥ 1 ⇔ 1 + x^2^ − y ≤ 0, convexa (es el epigrafo de x^2^ + 1).

**5. ¿Qué es un algoritmo 2-aproximado para un problema de minimizar?**

Uno que siempre devuelve un x con OPT ≤ c(x) ≤ 2·OPT: como mucho, el doble del óptimo.

**6. ¿Cuándo tiene un poliedro direcciones extremas?**

Si y solo si no está acotado.
