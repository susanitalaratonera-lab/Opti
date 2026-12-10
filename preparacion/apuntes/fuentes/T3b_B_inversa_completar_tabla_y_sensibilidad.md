# TEMA 3 (II) — B y B^−1^, completar la tabla y análisis de sensibilidad

Complemento a tus apuntes del Tema 3, con el mismo formato y el mismo ejemplo (las pinturas). Cubre lo que pidió el apartado 3 del examen pasado (2,75 puntos) y no estaba en los apuntes: **B y B^−1^**, **completar una tabla** y **sensibilidad** en b y en c.

## 0. Qué es y para qué sirve

Cuando ya tienes la tabla óptima, el examen suele pedir:

1. **La matriz básica B y su inversa B^−1^.**
2. **Completar** una tabla a la que le faltan números.
3. **Sensibilidad**: ¿qué pasa si cambia un beneficio (c~j~) o la cantidad de un recurso (b~i~)? ¿Sigue siendo óptima la misma solución? ¿Cuánto cambia el valor?

Lo bueno: **todo sale de la tabla óptima**, sin volver a hacer el símplex.

Tabla óptima de las pinturas (de los apuntes):

| | c~B~ | x~1~ | x~2~ | x~3~ | x~4~ | x~5~ | z̄ / x~B~ |
|---|---|---|---|---|---|---|---|
| **z~j~ − c~j~** | | 0 | 0 | −3/4 | −1/2 | 0 | −21 |
| x~1~ | −5 | 1 | 0 | 1/4 | −1/2 | 0 | 3 |
| x~2~ | −4 | 0 | 1 | −1/8 | 3/4 | 0 | 3/2 |
| x~5~ | 0 | 0 | 0 | 3/8 | −5/4 | 1 | 5/2 |

---

## Paso 1: B y B^−1^

**B** = las columnas de las variables **básicas** en la matriz **original** (la de la forma estándar), en el orden de las filas de la tabla.

Las básicas son x~1~, x~2~, x~5~. Sus columnas originales:

- x~1~: (6, 1, −1)
- x~2~: (4, 2, 1)
- x~5~: (0, 0, 1)

```
      | 6  4  0 |
B  =  | 1  2  0 |
      |-1  1  1 |
```

**B^−1^** no hay que calcularla: está en la tabla óptima **bajo las columnas que al principio formaban la identidad** (aquí, las holguras x~3~, x~4~, x~5~):

```
       |  1/4  -1/2  0 |
B⁻¹ =  | -1/8   3/4  0 |
       |  3/8  -5/4  1 |
```

¿Por qué? Porque cada pivotado equivale a multiplicar toda la tabla por la izquierda por la misma matriz. Al final, la tabla es B^−1^ · (tabla inicial), y la identidad inicial se ha convertido en B^−1^ · I = B^−1^.

**Comprobación** (suma puntos): B · B^−1^ = I. Por ejemplo, fila 1 de B por columna 1 de B^−1^: 6·(1/4) + 4·(−1/8) + 0 = 3/2 − 1/2 = 1 ✓. Y B^−1^ · b = x~B~: (1/4)·24 + (−1/2)·6 + 0·1 = 3 = x~1~ ✓.

Si en el problema había artificiales (M grande), la identidad inicial está formada por las **holguras de las "≤" y las artificiales**: B^−1^ se lee bajo esas columnas.

---

## Paso 2: completar una tabla (como en el examen)

Fórmulas (todas usan B^−1^, que ya tienes):

| Lo que falta | Fórmula |
|---|---|
| Columna de la variable j | y^j^ = B^−1^ · (columna original de j) |
| Fila z~j~ − c~j~ | z~j~ − c~j~ = c~B~ · y^j^ − c~j~ (las básicas dan 0) |
| Lado derecho | x~B~ = B^−1^ · b |
| Valor | z̄ = c~B~ · x~B~ |
| Duales | π = c~B~ · B^−1^ (= z~j~ − c~j~ de las holguras) |

**Ejemplo**: supón que en la tabla de las pinturas faltara la columna de x~2~ y su z~2~ − c~2~.

1. Columna original de x~2~: (4, 2, 1).
2. y^2^ = B^−1^ · (4, 2, 1):
   - fila 1: (1/4)·4 + (−1/2)·2 + 0·1 = 0
   - fila 2: (−1/8)·4 + (3/4)·2 + 0·1 = 1
   - fila 3: (3/8)·4 + (−5/4)·2 + 1·1 = 0
   → (0, 1, 0) ✓ (es básica, así que sale un vector unitario).
3. z~2~ − c~2~ = (−5)·0 + (−4)·1 + 0·0 − (−4) = 0 ✓.

**Receta del examen:**

1. Localiza B^−1^ bajo las columnas de la base inicial.
2. Calcula cada columna que falte con y^j^ = B^−1^ · A~j~.
3. Calcula z~j~ − c~j~, x~B~ y z̄.
4. Decide si es óptima mirando los signos de z~j~ − c~j~ (todos ≤ 0).

---

## Paso 3: sensibilidad en b (cambia la cantidad de un recurso)

**Qué afecta:** x~B~ = B^−1^ · b, así que un cambio en b puede hacer que alguna básica se vuelva **negativa** (se pierde la **factibilidad**). La fila z~j~ − c~j~ **no cambia** (la optimalidad no se pierde).

**Receta (b~i~ pasa a b~i~ + Δ):**

1. Coge la **columna i de B^−1^**.
2. Nuevo x~B~ = x~B~ actual + Δ · (columna i de B^−1^).
3. Exige que todas las componentes sean ≥ 0 → sale un intervalo para Δ.
4. Dentro del intervalo: la **base** sigue siendo óptima (cambian los valores de las variables) y **Δz̄ = π~i~ · Δ**.

### Ejemplo: materia prima A (b~1~ = 24)

Columna 1 de B^−1^: (1/4, −1/8, 3/8).

| Básica | Condición | Resultado |
|---|---|---|
| x~1~ | 3 + Δ/4 ≥ 0 | Δ ≥ −12 |
| x~2~ | 3/2 − Δ/8 ≥ 0 | Δ ≤ 12 |
| x~5~ | 5/2 + 3Δ/8 ≥ 0 | Δ ≥ −20/3 |

Juntando: **−20/3 ≤ Δ ≤ 12**, es decir, **b~1~ ∈ [52/3, 36] ≈ [17,33; 36]**.

Dentro del rango, cada tonelada más de A cambia z̄ en π~1~ = −3/4: **el beneficio sube 750 €**. Por ejemplo, con b~1~ = 36 (Δ = 12): beneficio = 21 + 12·(3/4) = **30**.

### Ejemplo: materia prima B (b~2~ = 6)

Columna 2 de B^−1^: (−1/2, 3/4, −5/4).

| Básica | Condición | Resultado |
|---|---|---|
| x~1~ | 3 − Δ/2 ≥ 0 | Δ ≤ 6 |
| x~2~ | 3/2 + 3Δ/4 ≥ 0 | Δ ≥ −2 |
| x~5~ | 5/2 − 5Δ/4 ≥ 0 | Δ ≤ 2 |

**−2 ≤ Δ ≤ 2**, es decir, **b~2~ ∈ [4, 8]**. Con b~2~ = 8: beneficio = 21 + 2·(1/2) = **22**.

---

## Paso 4: sensibilidad en c (cambia un beneficio o coste)

**Qué afecta:** solo la fila z~j~ − c~j~ (la **optimalidad**). x~B~ no cambia, así que **nunca se pierde la factibilidad**.

Hay dos casos:

| Variable | Qué cambia | Receta |
|---|---|---|
| **No básica** | Solo su propio z~j~ − c~j~ | Sigue siendo óptima mientras z~j~ − c~j~ = c~B~ · y^j^ − c~j~ ≤ 0 |
| **Básica** | Los z~k~ − c~k~ de **todas** las no básicas (porque cambia c~B~) | Pon c~j~ como incógnita en c~B~ y exige z~k~ − c~k~ ≤ 0 para **cada** no básica k |

Si el nuevo coste está dentro del rango: **la solución no cambia** y Δz̄ = Δc~j~ · x̄~j~ (si es básica; si es no básica, z̄ no cambia porque x~j~ = 0).

### Ejemplo: beneficio de exteriores (x~1~, básica, c~1~ = −5)

Con c~B~ = (c~1~, −4, 0), las no básicas son x~3~ y x~4~ (coste 0):

- x~3~: z~3~ − c~3~ = c~1~·(1/4) + (−4)·(−1/8) + 0 − 0 = c~1~/4 + 1/2 ≤ 0 ⇒ **c~1~ ≤ −2**
- x~4~: z~4~ − c~4~ = c~1~·(−1/2) + (−4)·(3/4) + 0 − 0 = −c~1~/2 − 3 ≤ 0 ⇒ **c~1~ ≥ −6**

Rango: **c~1~ ∈ [−6, −2]**, es decir, **beneficio de exteriores entre 2 y 6 mil €/t**.

- Si pasa a 6 (c~1~ = −6): la solución sigue siendo (3; 1,5) y el beneficio es 21 + 1·3 = **24**.

### ¿Y si se sale del rango? Ejemplo: exteriores pasa a dar 7 (c~1~ = −7)

1. Recalcula la fila: z~3~ − c~3~ = −7/4 + 1/2 = −5/4; z~4~ − c~4~ = 7/2 − 3 = **1/2 > 0** ⇒ ya no es óptima.
2. Nuevo z̄ = c~B~ · x~B~ = (−7)(3) + (−4)(3/2) = −27.
3. Sigue el símplex: **entra x~4~**. Columna de x~4~: (−1/2, 3/4, −5/4); solo la fila de x~2~ es positiva ⇒ **sale x~2~** (cociente (3/2)/(3/4) = 2).
4. Tras pivotar: x~4~ = 2, x~1~ = 3 + (1/2)·2 = 4, x~5~ = 5/2 + (5/4)·2 = 5, x~2~ = 0.
5. Nueva solución: **solo exteriores, 4 t, beneficio 28**. (Comprobación: 6·4 = 24 ✓, 4 ≤ 6 ✓, −4 ≤ 1 ✓.)

### Ejemplo: beneficio de interiores (x~2~, básica, c~2~ = −4)

- x~3~: (−5)(1/4) + c~2~(−1/8) ≤ 0 ⇒ −5/4 − c~2~/8 ≤ 0 ⇒ **c~2~ ≥ −10**
- x~4~: (−5)(−1/2) + c~2~(3/4) ≤ 0 ⇒ 5/2 + 3c~2~/4 ≤ 0 ⇒ **c~2~ ≤ −10/3**

Rango: beneficio de interiores entre **10/3 ≈ 3,33 y 10** mil €/t.

### Ejemplo de variable no básica (examen pasado)

En el examen, el juego de cartas (x~3~) no se fabricaba, con z~3~ − c~3~ = −1. Al bajar c~3~ (más beneficio) sube z~3~ − c~3~ en la misma cantidad. Sigue sin fabricarse mientras −1 + (−6 − c~3~) ≤ 0, es decir, **c~3~ ≥ −7**: el juego de cartas empezaría a fabricarse si su beneficio superase **7 €**.

---

## Resumen para el examen

1. **B** = columnas originales de las básicas (en el orden de las filas). **B^−1^** = lo que hay bajo la identidad inicial en la tabla final.
2. **Completar**: y^j^ = B^−1^A~j~; z~j~ − c~j~ = c~B~y^j^ − c~j~; x~B~ = B^−1^b; z̄ = c~B~x~B~.
3. **Cambio en b~i~**: x~B~ + Δ·(columna i de B^−1^) ≥ 0 → rango. Dentro: Δz̄ = π~i~Δ.
4. **Cambio en c~j~ no básica**: solo su z~j~ − c~j~ ≤ 0.
5. **Cambio en c~j~ básica**: incógnita en c~B~, exigir z~k~ − c~k~ ≤ 0 para **todas** las no básicas. Dentro: misma solución, Δz̄ = Δc~j~·x̄~j~.
6. **Frase clave**: un cambio en c puede hacer perder la optimalidad, nunca la factibilidad; un cambio en b puede hacer perder la factibilidad, nunca la optimalidad.
7. Al dar la respuesta en un problema de **máximo**, traduce los signos (beneficio = −z̄; "c~1~ ∈ [−6, −2]" es "beneficio entre 2 y 6").

## Preguntas

**1. ¿B^−1^ siempre está bajo las holguras?**

Está bajo las columnas que **formaban la identidad en la tabla inicial**. Si todas las restricciones eran "≤", son las holguras. Con M grande, son las holguras de las "≤" y las **artificiales** (no los excesos de las "≥", que entran con −1).

**2. En el rango de c~1~, ¿por qué no miro x~5~?**

Porque x~5~ es **básica**: su z~j~ − c~j~ es 0 siempre. Solo se miran las **no básicas** (aquí x~3~ y x~4~).

**3. Si un cambio en b me saca del rango, ¿qué hago?**

La base deja de ser factible (alguna básica sale negativa). Habría que seguir con el **símplex dual**, que no entra en el temario; en el examen basta con decir que fuera del rango el precio sombra ya no es válido y hay que recalcular.

**4. ¿El precio sombra me dice cuánto cambia el valor o la solución?**

El **valor**: Δz̄ = π~i~ · Δb~i~. La solución (los valores de x) también cambia, según x~B~ = B^−1^b, pero la base (qué variables son positivas) se mantiene dentro del rango.

**5. ¿Y si una holgura es básica, como x~5~?**

Esa restricción no está saturada (sobran 5/2): su precio sombra es 0 y puedes reducir su b~i~ hasta gastar la holgura (Δ ≥ −5/2) sin que cambie nada.
