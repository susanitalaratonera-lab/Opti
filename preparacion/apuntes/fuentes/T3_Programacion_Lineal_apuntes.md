# TEMA 3 — Programación lineal: símplex, M grande y dual

Apuntes pasados a limpio a partir de las fotos (págs. 2–10). La pág. 1 (forma estándar y tabla inicial de las pinturas) no estaba entre las fotos y se ha reconstruido a partir de las tablas siguientes; va marcada con ✱. Las notas a mano van en recuadros rojos.

## ✱ Ejemplo principal: las pinturas (PEC)

Una empresa fabrica pintura de exteriores (x~1~, toneladas) y de interiores (x~2~, toneladas). Beneficio en miles de euros:

```
máx  5x1 + 4x2
s.a. 6x1 + 4x2 ≤ 24    (materia prima A)
      x1 + 2x2 ≤ 6     (materia prima B)
     -x1 +  x2 ≤ 1     (demanda)
      x1, x2 ≥ 0
```

### ✱ Paso 0: pasar a forma estándar (minimizar con holguras)

Se hacen dos cambios:

1. **Máx → mín**: se cambia el signo de los costes, máx 5x~1~ + 4x~2~ = −mín (−5x~1~ − 4x~2~).
2. **Una holgura por cada "≤"**, sumando: x~3~, x~4~, x~5~ ≥ 0.

```
mín  -5x1 - 4x2
s.a. 6x1 + 4x2 + x3           = 24
      x1 + 2x2      + x4      = 6
     -x1 +  x2           + x5 = 1
      x1, ..., x5 ≥ 0
```

Por tanto, c = (−5, −4, 0, 0, 0) y b = (24, 6, 1).

### ✱ Paso 1: tabla inicial

La base inicial son las holguras (x~3~, x~4~, x~5~), porque sus columnas forman la identidad.

- Costes de las básicas: c~B~ = (0, 0, 0).
- Fila z~j~ − c~j~ = c~B~ · (columna j) − c~j~ = −c~j~ (porque c~B~ = 0).
- z̄ = c~B~ · b = 0.

| | c~B~ | x~1~ | x~2~ | x~3~ | x~4~ | x~5~ | z̄ / x~B~ |
|---|---|---|---|---|---|---|---|
| **z~j~ − c~j~** | | **5** | 4 | 0 | 0 | 0 | 0 |
| x~3~ | 0 | **[6]** | 4 | 1 | 0 | 0 | 24 |
| x~4~ | 0 | 1 | 2 | 0 | 1 | 0 | 6 |
| x~5~ | 0 | −1 | 1 | 0 | 0 | 1 | 1 |

## Paso 2: el bucle (se repite en cada tabla)

**A) Criterio de entrada.** Se mira la fila z~j~ − c~j~:

- Si todos son ≤ 0, la tabla es óptima y se termina.
- Si no, entra la variable con el mayor z~j~ − c~j~ positivo (si hay empate, la de menor índice).

Aquí el mayor es 5, así que **entra x~1~**.

**B) Criterio de salida.** Se divide x~B~ entre la columna de la variable que entra, solo donde el elemento es > 0, y sale la fila del cociente mínimo:

- x~3~: 24/6 = 4 (mínimo)
- x~4~: 6/1 = 6
- x~5~: el elemento es −1, no se considera

::: nota
✎ "x~3~, x~4~, x~5~" se refiere a la fila de cada variable básica (la columna c~B~ / x~B~ de la izquierda).\
✎ Si hay empate en el cociente, sale la de menor índice.
:::

Sale x~3~ y el pivote es 6. Si toda la columna fuese ≤ 0, el problema no tendría óptimo finito.

**C) Pivotado.**

- **Fila del pivote**: se divide entera entre el pivote.
- **Todo lo demás**, incluida la fila z~j~ − c~j~ y z̄, con la regla del cuadrado:
  nuevo = viejo − (elemento de su fila en la columna pivote × elemento de su columna en la fila pivote) / pivote.
- En la columna c~B~ y en la etiqueta de la fila se cambia x~3~ por x~1~, con coste −5.

Dos ejemplos de la regla del cuadrado:

- Fila x~4~, columna x~2~: 2 − (1·4)/6 = 4/3
- z̄: 0 − (5·24)/6 = −20

### Tabla 1

| | c~B~ | x~1~ | x~2~ | x~3~ | x~4~ | x~5~ | z̄ / x~B~ |
|---|---|---|---|---|---|---|---|
| **z~j~ − c~j~** | | 0 | **2/3** | −5/6 | 0 | 0 | −20 |
| x~1~ | −5 | 1 | 2/3 | 1/6 | 0 | 0 | 4 |
| x~4~ | 0 | 0 | **[4/3]** | −1/6 | 1 | 0 | 2 |
| x~5~ | 0 | 0 | 5/3 | 1/6 | 0 | 1 | 5 |

Comprobación rápida: z̄ = c~B~ · x~B~ = (−5)(4) = −20, y las columnas de las básicas forman la identidad.

- **Entrada**: el único positivo es 2/3, **entra x~2~**.
- **Salida**: 4/(2/3) = 6, 2/(4/3) = 3/2 (mínimo), 5/(5/3) = 3. **Sale x~4~**, pivote 4/3.

### Tabla 2

| | c~B~ | x~1~ | x~2~ | x~3~ | x~4~ | x~5~ | z̄ / x~B~ |
|---|---|---|---|---|---|---|---|
| **z~j~ − c~j~** | | 0 | 0 | −3/4 | −1/2 | 0 | −21 |
| x~1~ | −5 | 1 | 0 | 1/4 | −1/2 | 0 | 3 |
| x~2~ | −4 | 0 | 1 | −1/8 | 3/4 | 0 | 3/2 |
| x~5~ | 0 | 0 | 0 | 3/8 | −5/4 | 1 | 5/2 |

Todos los z~j~ − c~j~ son ≤ 0, así que la tabla es **óptima**.

## Paso 3: leer la solución

- Las básicas toman el valor de la columna derecha: x~1~ = 3, x~2~ = 3/2, x~5~ = 5/2.
- Las no básicas valen 0: x~3~ = x~4~ = 0, es decir, las materias primas A y B se agotan.
- z̄ = −21 es el mínimo del problema cambiado de signo, así que el **máximo beneficio es 21 (21.000 €)**, fabricando 3 t de exteriores y 1,5 t de interiores.

## Resumen para el examen

1. Pasar a mín (cambiar signos de c) y añadir holguras.
2. Tabla inicial con las holguras en la base; z~j~ − c~j~ = −c~j~.
3. Entra el mayor z~j~ − c~j~ > 0.
4. Sale el mínimo cociente x~B~ / columna, solo con elementos > 0.
5. Fila pivote entre el pivote; el resto con la regla del cuadrado.
6. Repetir hasta que todos los z~j~ − c~j~ sean ≤ 0.
7. Si era de máx, cambiar el signo de z̄ al final.

## Preguntas

**1. Para resolver por el método símplex, ¿siempre tenemos que pasarlo a minimizar? (excepto si el problema ya pide minimizarlo)**

Sí, con el método de tu profesor siempre se pasa a minimizar. Todos los criterios de los apuntes (entra el mayor z~j~ − c~j~ > 0, óptimo cuando todos son ≤ 0) están escritos para un problema de mínimo. Si te piden maximizar, cambias el signo de los costes, resuelves, y al final cambias el signo de z̄. Existe una versión del símplex que maximiza directamente con los criterios al revés, pero no es la de tus apuntes y mezclarlas es la forma más fácil de equivocarse.

**2. ¿El coste de cada variable básica siempre es 0 al principio? Entonces, ¿z siempre va a ser 0 y la fila z~j~ − c~j~ siempre va a ser −c~j~?**

Sí, siempre que la base inicial sean solo variables de holgura, que es lo que pasa cuando todas las restricciones son "≤" con b ≥ 0 (como en tu examen modelo). Las holguras tienen coste 0, así que c~B~ = (0, …, 0), z̄ = 0 y la fila z~j~ − c~j~ es simplemente −c~j~. La excepción es cuando hay restricciones "≥" o "=": ahí hacen falta variables artificiales con coste M (método de la M grande). Entonces c~B~ ya no es todo ceros, y tienes que calcular z~j~ − c~j~ = c~B~ · (columna j) − c~j~ y z̄ = c~B~ · b de verdad.

**3. ¿Cómo sabes que x~1~ tiene coste −5? ¿Por la matriz c = (−5, −4, 0, 0, 0)?**

Exacto, sale del vector de costes c, que son los coeficientes de la función objetivo ya pasada a mínimo: mín −5x~1~ − 4x~2~ + 0x~3~ + 0x~4~ + 0x~5~ da c = (−5, −4, 0, 0, 0). Cuando una variable entra en la base, en la columna c~B~ escribes su componente de c: x~1~ → −5, x~2~ → −4, cualquier holgura → 0. Ese valor no cambia nunca durante el algoritmo; lo único que cambia es qué variables están en la base.

## M GRANDE

**Ejercicio 11 del boletín** con el mismo formato de tabla. El método es el de antes; solo cambia cómo se construye la tabla inicial.

```
máx  2x1 + x2 + x3
s.a. 2x1       - x3 ≥ 3
      x1 + 2x2 + x3 ≤ 6
     3x1 + 2x2      ≤ 6
      x ≥ 0
```

### Paso 0: forma estándar con la artificial

1. **Máx → mín**: mín −2x~1~ − x~2~ − x~3~.
2. **Holguras**: la "≥" lleva holgura restando (x~4~); las "≤" llevan holgura sumando (x~5~, x~6~).
3. **Artificial**: la fila 1 no tiene un +1 propio (x~4~ entra con −1), así que se le suma una variable artificial x~7~^a^ con coste **M** (un número enorme) en la función objetivo.

```
mín  -2x1 - x2 - x3 + M·x7a
s.a. 2x1       - x3 - x4           + x7a = 3
      x1 + 2x2 + x3      + x5            = 6
     3x1 + 2x2                + x6       = 6
```

Por tanto, c = (−2, −1, −1, 0, 0, 0, M). La base inicial es (x~7~^a^, x~5~, x~6~), cuyas columnas forman la identidad.

### Tabla inicial

Ahora c~B~ = (M, 0, 0), así que la fila z~j~ − c~j~ **ya no es −c~j~**; hay que calcular c~B~ · (columna j) − c~j~:

- x~1~: M·2 − (−2) = 2M + 2
- x~2~: M·0 − (−1) = 1
- x~3~: M·(−1) − (−1) = −M + 1
- x~4~: M·(−1) − 0 = −M
- x~7~^a^: M·1 − M = 0 (las básicas siempre dan 0)
- z̄ = c~B~ · b = 3M

| | c~B~ | x~1~ | x~2~ | x~3~ | x~4~ | x~5~ | x~6~ | x~7~^a^ | z̄ / x~B~ |
|---|---|---|---|---|---|---|---|---|---|
| **z~j~ − c~j~** | | **2M+2** | 1 | −M+1 | −M | 0 | 0 | 0 | 3M |
| x~7~^a^ | M | **[2]** | 0 | −1 | −1 | 0 | 0 | 1 | 3 |
| x~5~ | 0 | 1 | 2 | 1 | 0 | 1 | 0 | 0 | 6 |
| x~6~ | 0 | 3 | 2 | 0 | 0 | 0 | 1 | 0 | 6 |

Para comparar expresiones con M, manda el coeficiente de M: cualquier cosa con +M es mayor que cualquier número, y con −M es negativa.

- **Entrada**: el mayor es 2M + 2, **entra x~1~**.
- **Salida**: 3/2 (mínimo), 6/1 = 6, 6/3 = 2. **Sale x~7~^a^**, pivote 2.

### Tabla 1

Fila pivote entre 2; el resto con la regla del cuadrado. Por ejemplo, z̄: 3M − (2M+2)·3/2 = −3.

| | c~B~ | x~1~ | x~2~ | x~3~ | x~4~ | x~5~ | x~6~ | x~7~^a^ | z̄ / x~B~ |
|---|---|---|---|---|---|---|---|---|---|
| **z~j~ − c~j~** | | 0 | 1 | **2** | 1 | 0 | 0 | −M−1 | −3 |
| x~1~ | −2 | 1 | 0 | −1/2 | −1/2 | 0 | 0 | 1/2 | 3/2 |
| x~5~ | 0 | 0 | 2 | 3/2 | 1/2 | 1 | 0 | −1/2 | 9/2 |
| x~6~ | 0 | 0 | 2 | **[3/2]** | 3/2 | 0 | 1 | −3/2 | 3/2 |

La artificial ya salió de la base y las M han desaparecido de z̄: ya estamos en una solución factible del problema original.

- **Entrada**: el mayor es 2, **entra x~3~**.
- **Salida**: x~1~ tiene −1/2, no se considera; x~5~: (9/2)/(3/2) = 3; x~6~: (3/2)/(3/2) = 1 (mínimo). **Sale x~6~**, pivote 3/2.

### Tabla 2

| | c~B~ | x~1~ | x~2~ | x~3~ | x~4~ | x~5~ | x~6~ | x~7~^a^ | z̄ / x~B~ |
|---|---|---|---|---|---|---|---|---|---|
| **z~j~ − c~j~** | | 0 | −5/3 | 0 | −1 | 0 | −4/3 | −M+1 | −5 |
| x~1~ | −2 | 1 | 2/3 | 0 | 0 | 0 | 1/3 | 0 | 2 |
| x~5~ | 0 | 0 | 0 | 0 | −1 | 1 | −1 | 1 | 3 |
| x~3~ | −1 | 0 | 4/3 | 1 | 1 | 0 | 2/3 | −1 | 1 |

Todos los z~j~ − c~j~ son ≤ 0 (−M + 1 es negativo porque M es enorme), así que la tabla es **óptima**.

### Solución

- x~1~ = 2, x~2~ = 0, x~3~ = 1; holguras x~4~ = 0, x~5~ = 3, x~6~ = 0.
- z̄ = −5, luego el **máximo es 5**.
- Comprobación: 2·2 − 1 = 3 ≥ 3, 2 + 0 + 1 = 3 ≤ 6, 3·2 + 0 = 6 ≤ 6.

### Qué cambia respecto al caso solo con "≤"

1. Cada "≥" lleva holgura restando **y** una artificial sumando; cada "=" lleva solo la artificial.
2. Las artificiales tienen coste M en c (siempre +M, porque ya estás minimizando).
3. La base inicial son las artificiales más las holguras de las "≤".
4. La fila z~j~ − c~j~ y z̄ iniciales hay que calcularlas con c~B~, y salen con M.
5. Al final:
   - Si todas las artificiales están fuera de la base (o valen 0), la solución es válida.
   - Si en la tabla óptima queda una artificial en la base con valor ≠ 0, el problema original **no tiene soluciones factibles** (es lo que pasa en el ejercicio 12).

<div class="salto"></div>

# DUAL

## 0. Qué es el dual y para qué sirve

Cada problema de programación lineal (el **primal**) tiene asociado otro problema (el **dual**) construido con los mismos datos, pero "dado la vuelta":

- Cada **restricción** del primal se convierte en una **variable** del dual (π~1~, π~2~, …).
- Cada **variable** del primal se convierte en una **restricción** del dual.
- Si el primal minimiza, el dual maximiza.

**Intuición** (es el ejemplo de la dieta de los apuntes): el primal busca la dieta más barata que cumpla unos mínimos de nutrientes. El dual es un farmacéutico que vende los nutrientes sueltos y quiere ponerles precio (π~i~) para ganar lo máximo, pero sin que ningún alimento salga más barato comprado que "fabricado" con sus pastillas. **Las variables duales son precios de los recursos o restricciones.**

**Para qué sirve:**

1. **Precios sombra**: π~i~ dice cuánto cambia el óptimo si aumentas en una unidad el lado derecho b~i~. En las pinturas: cuánto ganarías con una tonelada más de materia prima.
2. **Certificado de optimalidad**: si encuentras una solución del primal y otra del dual con el mismo valor, las dos son óptimas.
3. **Cotas**: cualquier solución factible del dual acota el óptimo del primal (ejercicio 13 d).
4. **Base del análisis de sensibilidad**.

Lo mejor: **no hay que resolver el dual**. Su solución óptima ya está en la tabla final del símplex.

---

## Ejemplo principal: las pinturas (PEC)

Primal ya en mínimo y forma estándar (x~1~ = exteriores, x~2~ = interiores):

```
mín  -5x1 - 4x2
s.a. 6x1 + 4x2 + x3           = 24   (materia prima A)
      x1 + 2x2      + x4      = 6    (materia prima B)
     -x1 +  x2           + x5 = 1    (demanda)
```

Tabla óptima (la que obtuvimos):

| | c~B~ | x~1~ | x~2~ | x~3~ | x~4~ | x~5~ | z̄ / x~B~ |
|---|---|---|---|---|---|---|---|
| **z~j~ − c~j~** | | 0 | 0 | −3/4 | −1/2 | 0 | −21 |
| x~1~ | −5 | 1 | 0 | 1/4 | −1/2 | 0 | 3 |
| x~2~ | −4 | 0 | 1 | −1/8 | 3/4 | 0 | 3/2 |
| x~5~ | 0 | 0 | 0 | 3/8 | −5/4 | 1 | 5/2 |

## Paso 1: formular el dual

Siempre con el **primal en mínimo** (el mismo que usas en el símplex). La regla está en la tabla de "Conceptos generales de dualidad" de los apuntes:

| Primal (mín) | → | Dual (máx) |
|---|---|---|
| Restricción i con "≥" | → | π~i~ ≥ 0 |
| Restricción i con "≤" | → | π~i~ ≤ 0 |
| Restricción i con "=" | → | π~i~ libre |
| Variable x~j~ ≥ 0 | → | restricción j con "≤ c~j~" |
| Variable x~j~ ≤ 0 | → | restricción j con "≥ c~j~" |
| Variable x~j~ libre | → | restricción j con "= c~j~" |

**Receta:**

1. Una variable π~i~ por cada restricción del primal.
2. **Objetivo del dual**: máx b~1~π~1~ + b~2~π~2~ + … (los lados derechos pasan a ser los costes).
3. **Una restricción del dual por cada variable del primal**: se coge la **columna** de esa variable en A, se multiplica por π y se compara con su coste c~j~. Es decir, A^T^π ≤ c: las columnas de A pasan a ser filas.
4. **Signos de π** según la tabla.

**Aplicado a las pinturas** (restricciones originales "≤", con b = (24, 6, 1), c = (−5, −4)):

- Objetivo: máx 24π~1~ + 6π~2~ + π~3~
- Columna de x~1~ en A: (6, 1, −1) → 6π~1~ + π~2~ − π~3~ ≤ −5
- Columna de x~2~ en A: (4, 2, 1) → 4π~1~ + 2π~2~ + π~3~ ≤ −4
- Restricciones "≤" → π~1~, π~2~, π~3~ ≤ 0

```
máx  24π1 + 6π2 + π3
s.a. 6π1 +  π2 - π3 ≤ -5
     4π1 + 2π2 + π3 ≤ -4
     π1, π2, π3 ≤ 0
```

**Nota sobre "el dual del problema en forma estándar"** (lo que pide la PEC): si dualizas la versión con holguras (todo "="), las π salen libres, pero las columnas de las holguras añaden las restricciones π~1~ ≤ 0, π~2~ ≤ 0, π~3~ ≤ 0 (por ejemplo, la columna de x~3~ es (1, 0, 0) con coste 0, y da π~1~ ≤ 0). **Es exactamente el mismo problema**, así que puedes escribirlo de cualquiera de las dos formas.

---

## Paso 2: leer la solución óptima del dual en la tabla

Por la Proposición 2.9 de los apuntes: π = c~B~ · B^−1^. En la práctica no hace falta multiplicar nada, porque se lee directamente en la fila z~j~ − c~j~:

| Tipo de restricción i | Dónde está π~i~ en la tabla óptima |
|---|---|
| "≤" (con holgura +1) | z~j~ − c~j~ de su **holgura** |
| "≥" o "=" (con artificial) | z~j~ − c~j~ de su **artificial**, quitando el término M |

En las pinturas, todas son "≤":

π = (z~3~ − c~3~, z~4~ − c~4~, z~5~ − c~5~) = (−3/4, −1/2, 0)

Si quieres comprobarlo con la fórmula, B^−1^ está bajo las columnas x~3~, x~4~, x~5~ (las que eran la identidad al principio):

π~1~ = (−5)(1/4) + (−4)(−1/8) + 0·(3/8) = −5/4 + 1/2 = −3/4 ✓

---

## Paso 3: comprobar que es óptima

Es lo que pide el apartado 4 de la PEC. Tres comprobaciones:

**a) Factibilidad dual**: sustituir π en las restricciones del dual.

- 6(−3/4) + (−1/2) − 0 = −5 ≤ −5 ✓
- 4(−3/4) + 2(−1/2) + 0 = −4 ≤ −4 ✓
- π ≤ 0 ✓

**b) Mismo valor que el primal (dualidad fuerte)**:

- 24(−3/4) + 6(−1/2) + 1·0 = −18 − 3 = **−21 = z̄** ✓

Por el Corolario 2.1, si las dos soluciones son factibles y tienen el mismo valor, ambas son óptimas.

**c) Holguras complementarias (Teorema 2.4)**: en el óptimo, "o la holgura es 0, o el precio es 0":

- π~1~ · x~3~ = (−3/4) · 0 = 0 ✓
- π~2~ · x~4~ = (−1/2) · 0 = 0 ✓
- π~3~ · x~5~ = 0 · (5/2) = 0 ✓
- Y al revés: x~1~ = 3 > 0 y x~2~ = 3/2 > 0, así que sus restricciones duales se cumplen con **igualdad** (−5 = −5 y −4 = −4) ✓

---

## Paso 4: interpretar (precios sombra)

La regla de los apuntes es ∂z̄/∂b~i~ = π~i~: si b~i~ sube una unidad, z̄ cambia π~i~ unidades.

Como el problema original era de **máximo** y z̄ es el mínimo con el signo cambiado, el beneficio cambia en −π~i~:

| Restricción | π~i~ | Holgura | Lectura |
|---|---|---|---|
| Materia prima A | −3/4 | x~3~ = 0, **saturada** | 1 t más de A → beneficio +3/4 (750 €) |
| Materia prima B | −1/2 | x~4~ = 0, **saturada** | 1 t más de B → beneficio +1/2 (500 €) |
| Demanda | 0 | x~5~ = 5/2, **no saturada** | relajarla no aporta nada |

**Respuesta tipo al apartado 4 de la PEC:** "Las restricciones de las materias primas A y B se saturan (precios sombra distintos de 0, holguras x~3~ = x~4~ = 0): se gastan enteras y son las que limitan el beneficio. La de la demanda no se satura (sobran 5/2 unidades de holgura), por eso su precio sombra es 0."

Dos matices:

- El precio sombra solo vale **mientras la base siga siendo factible** (lo que los apuntes llaman rango de variación de b~i~). Fuera de ese rango hay que recalcular.
- Si te piden el dual del **máximo original** sin pasar a mínimo, sale lo mismo con el signo cambiado: mín 24w~1~ + 6w~2~ + w~3~, con 6w~1~ + w~2~ − w~3~ ≥ 5, 4w~1~ + 2w~2~ + w~3~ ≥ 4, w ≥ 0, y solución **w = (3/4, 1/2, 0)** con valor **21**. Usa la versión del mínimo, que es la de los apuntes, y menciona esta si quieres hablar de beneficios en positivo.

---

## Pregunta: entonces, si me pide beneficios máximos y lo tengo en mínimo, ¿lo cambio de signo?

Sí. Al terminar, cambias el signo de z̄ para dar el beneficio máximo. Y para interpretar los precios sombra en beneficios, también les cambias el signo.

En las pinturas:

| | Lo que sale en la tabla (mínimo) | Lo que respondes (máximo) |
|---|---|---|
| Valor óptimo | z̄ = −21 | Beneficio máximo = 21 (21.000 €) |
| Precio sombra materia A | π~1~ = −3/4 | +3/4: una tonelada más de A da +750 € |
| Precio sombra materia B | π~2~ = −1/2 | +1/2: una tonelada más de B da +500 € |
| Precio sombra demanda | π~3~ = 0 | 0: no cambia nada |

Lo que **no** cambia de signo:

- Los valores de las variables (x~1~ = 3, x~2~ = 1,5): son las mismas en el mínimo y en el máximo.
- La solución del dual que escribes cuando te piden "¿cuál es la solución óptima del dual?": das π = (−3/4, −1/2, 0) tal cual, con valor −21, porque es la solución del dual que has formulado a partir del mínimo. El signo solo se cambia al explicar con palabras cuánto beneficio se gana.

Después lo traduces al problema original:

| | π negativo | π positivo |
|---|---|---|
| Original de **máximo** (beneficios) | el beneficio **sube** \|π\| | el beneficio **baja** π |
| Original de **mínimo** (costes) | el coste **baja** \|π\| | el coste **sube** π |
