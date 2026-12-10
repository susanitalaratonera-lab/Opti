# TEMA 6 — Optimización no lineal con restricciones: condiciones KKT

Mismo formato que los apuntes del Tema 3. En el examen pasado fue la pregunta 6 (**2,5 puntos**), con un esquema fijo que es el mismo del boletín:

1. ¿Son **factibles** estos puntos? ¿Interior o frontera? Valor de f y una **cota** del óptimo.
2. ¿Son **puntos KKT**? Calcular los **multiplicadores**.
3. ¿Son **óptimos locales o globales**?
4. **Sensibilidad**: si cambia el lado derecho de una restricción, estimar el nuevo óptimo.

## 0. Qué son las KKT y para qué sirven

Sin restricciones, en un mínimo se cumple ∇f = 0. Con restricciones no: en un punto de la **frontera** no puedes moverte en cualquier dirección, así que el gradiente no tiene por qué anularse. Lo que pasa es que **−∇f queda "tapado" por los gradientes de las restricciones activas**: cualquier dirección que baje f te saca de la región.

Las condiciones de **Karush-Kuhn-Tucker (KKT)** escriben eso con ecuaciones. Son a la PNL lo que el dual es a la PL: los **multiplicadores** u, v son **precios sombra** de las restricciones.

---

## El teorema KKT (para escribirlo tal cual)

**Problema en forma estándar:**

mín f(x) s.a. g~i~(x) ≤ 0 (i = 1..m), h~j~(x) = 0 (j = 1..l)

**Hipótesis:**

- x̄ es factible;
- f y las g~i~ **activas** son diferenciables en x̄ (las inactivas, continuas); las h~j~ son continuamente diferenciables;
- **LICQ** (cualificación de restricciones): los gradientes de las g~i~ activas y de las h~j~ en x̄ son **linealmente independientes**.

**Tesis:** si x̄ es mínimo local, existen escalares **únicos** u~i~ y v~j~ tales que

| Nombre | Condición |
|---|---|
| Factibilidad dual (ecuación del gradiente) | ∇f(x̄) + Σ u~i~∇g~i~(x̄) + Σ v~j~∇h~j~(x̄) = 0 |
| Signo | u~i~ ≥ 0, v~j~ **libres** |
| Holguras complementarias | u~i~ · g~i~(x̄) = 0 (inactiva ⇒ u~i~ = 0) |
| Factibilidad primal | g(x̄) ≤ 0, h(x̄) = 0 |

**Lo que dice y lo que NO dice:**

| Afirmación | ¿Verdad? |
|---|---|
| Mínimo local (con LICQ) ⇒ punto KKT | Sí: KKT es **necesaria** |
| Punto KKT ⇒ mínimo local | **No** en general (máximos y sillas también pueden ser KKT) |
| Problema **convexo** y punto KKT ⇒ **mínimo global** | Sí: con convexidad es **suficiente** |
| Factible, con LICQ y **no** KKT ⇒ no es mínimo local | Sí |

**Problema convexo** = f convexa, g~i~ convexas, h~j~ **afines** (Tema 1).

---

## Ejemplo principal: Boletín T6, problema 5

```
máx  x + 3y
s.a. x² + 5y² ≤ 105
     x ≥ 0
     y ≥ 4
```

¿Es (5, 4) un punto KKT? ¿Es el óptimo? ¿Qué pasa si la primera restricción pasa a ≤ 107?

### Paso 0: pasar a la forma estándar (mín, g ≤ 0, h = 0)

Es el error número uno si no se hace. Igual que en el símplex, **siempre a mínimo**:

1. **Máx → mín**: F = −x − 3y.
2. **Cada restricción como g ≤ 0** (todo a la izquierda; las "≥" se pasan restando):
   - g~1~ = x^2^ + 5y^2^ − 105 ≤ 0
   - g~2~ = −x ≤ 0 (las **cotas de las variables también son restricciones**)
   - g~3~ = 4 − y ≤ 0

### Paso 1: tabla de gradientes

| Función | Gradiente | En (5, 4) |
|---|---|---|
| F = −x − 3y | (−1, −3) | (−1, −3) |
| g~1~ = x^2^ + 5y^2^ − 105 | (2x, 10y) | (10, 40) |
| g~2~ = −x | (−1, 0) | (−1, 0) |
| g~3~ = 4 − y | (0, −1) | (0, −1) |

### Paso 2: factibilidad y restricciones activas

Se sustituye el punto en **todas** las restricciones:

| Restricción | Valor en (5, 4) | ¿Se cumple? | ¿Activa? |
|---|---|---|---|
| g~1~ | 25 + 80 − 105 = 0 | Sí | **Sí** (= 0) |
| g~2~ | −5 < 0 | Sí | No |
| g~3~ | 4 − 4 = 0 | Sí | **Sí** |

**Factible y de frontera**, con activas I = {1, 3}. Si hubiera salido infactible: **no es KKT** y se termina.

### Paso 3: LICQ

Gradientes activos: (10, 40) y (0, −1). Determinante: 10·(−1) − 40·0 = −10 ≠ 0 ⇒ **linealmente independientes** ✓ (el teorema se puede aplicar).

### Paso 4: el sistema KKT (inactivas con u = 0)

∇F + u~1~∇g~1~ + u~3~∇g~3~ = 0, con u~2~ = 0 por estar g~2~ inactiva:

(−1, −3) + u~1~(10, 40) + u~3~(0, −1) = (0, 0)

- Componente x: −1 + 10u~1~ = 0 ⇒ **u~1~ = 1/10**
- Componente y: −3 + 40·(1/10) − u~3~ = 0 ⇒ **u~3~ = 1**

### Paso 5: signos

u~1~ = 1/10 ≥ 0 y u~3~ = 1 ≥ 0 ⇒ **(5, 4) es un punto KKT**.

(Si algún u~i~ saliera negativo, o el sistema no tuviera solución: **no es KKT**.)

### Paso 6: ¿óptimo global? (convexidad)

- F = −x − 3y es lineal ⇒ convexa.
- g~1~: hessiana diag(2, 10), definida positiva ⇒ convexa.
- g~2~, g~3~: lineales ⇒ convexas.
- No hay igualdades.

⇒ **Problema convexo** ⇒ todo punto KKT es **óptimo global**. **(5, 4) es el óptimo, con beneficio 5 + 12 = 17.**

### Paso 7: sensibilidad (los multiplicadores son precios sombra)

Regla: si una restricción se **relaja** en Δ (se le da más margen), la función objetivo **mejora ≈ u~i~·Δ**. Si se **endurece**, empeora lo mismo.

- **g~1~ pasa a ≤ 107** (relaja 2): el beneficio mejora ≈ u~1~·2 = 0,2 ⇒ **≈ 17,2**.
- **y ≥ 5** (endurece g~3~ en 1): el beneficio empeoraría ≈ u~3~·1 = 1 ⇒ ≈ 16. **Pero ojo**: con y = 5, x^2^ ≤ 105 − 125 < 0: el problema se vuelve **infactible** (y como mucho √21 ≈ 4,58). La estimación solo vale para cambios **pequeños**. Este comentario da puntos.

---

## Ejemplo de examen: pregunta 6 del curso pasado (resumido)

```
máx  -(x-2)² - (y-1)² + (1-z)²
s.a. x² + y² + z² ≤ 9,   x + y + z² ≤ 12,   x² - z = 2
     x ≥ 0,   y ≥ 1,   z ≤ 3
```

**Paso 0**: F = (x−2)^2^ + (y−1)^2^ − (1−z)^2^; g~1~ = x^2^+y^2^+z^2^−9; g~2~ = x+y+z^2^−12; g~3~ = −x; g~4~ = 1−y; g~5~ = z−3; h = x^2^−z−2.

**Paso 1**: ∇F = (2(x−2), 2(y−1), 2(1−z)); ∇g~1~ = (2x, 2y, 2z); ∇g~4~ = (0, −1, 0); ∇h = (2x, 0, −1).

**Paso 2 (factibilidad)**:

| Punto | Resultado | f |
|---|---|---|
| (√2, 3, 0) | g~1~: 2 + 9 = 11 > 9 ⇒ **infactible** ⇒ no es KKT | — |
| (2, 1, 2) | g~1~ = 0 y y = 1: **activas g~1~, g~4~**; h ✓ | 1 |
| (1, 2, −1) | factible, **ninguna desigualdad activa**; h ✓ | 2 |

Cota: al **maximizar**, cualquier punto factible da una **cota inferior**: f* ≥ 2.

Matiz: con una igualdad, la región es una superficie y ningún punto es interior en sentido estricto. Lo que se mira es qué **desigualdades** están activas.

**Pasos 3–5 en (2, 1, 2)**: ∇F = (0, 0, −2), ∇g~1~ = (4, 2, 4), ∇g~4~ = (0, −1, 0), ∇h = (4, 0, −1). LICQ: det = 20 ≠ 0 ✓.

- x: 4u~1~ + 4v = 0 ⇒ v = −u~1~
- y: 2u~1~ − u~4~ = 0 ⇒ u~4~ = 2u~1~
- z: −2 + 4u~1~ − v = 0 ⇒ 5u~1~ = 2 ⇒ **u~1~ = 2/5, u~4~ = 4/5, v = −2/5** (v libre) ⇒ **es KKT**.

**En (1, 2, −1)**: solo cuenta h. (−2 + 2v, 2, 4 − v) = 0 es imposible (la segunda componente vale 2) ⇒ **no es KKT** ⇒ (cumple LICQ) **no es óptimo local**.

**Paso 6**: el problema **no es convexo** (la igualdad x^2^ − z = 2 no es afín). KKT no garantiza nada global. De hecho, f(1, 2, −1) = 2 > 1 = f(2, 1, 2) ⇒ **(2, 1, 2) no es el máximo global** (sí es máximo local).

**Paso 7**: si g~1~ pasa a ≤ 8,5 (se **endurece** 0,5): f empeora ≈ u~1~·0,5 = 0,2 ⇒ **f ≈ 0,8**.

---

## Dualidad lagrangiana (teoría corta)

- **Lagrangiana**: L(x, u, v) = f(x) + Σ u~i~g~i~(x) + Σ v~j~h~j~(x).
- **Dual**: máx L~D~(u, v) con u ≥ 0 y v libre, donde L~D~(u, v) = ínf~x~ L(x, u, v).
- **Dualidad débil**: f(x) ≥ L~D~(u, v) para cualquier par factible. (Porque u ≥ 0, g ≤ 0 y h = 0 ⇒ Σ u~i~g~i~ + Σ v~j~h~j~ ≤ 0.)
- **Duality gap**: diferencia entre el óptimo primal y el dual. Puede ser > 0 en problemas **no convexos**.
- **Dualidad fuerte**: si el problema es **convexo** y cumple **Slater** (existe un punto con g < 0 estrictamente y h = 0), no hay gap.
- Si no hay gap, **los multiplicadores KKT son las variables duales**.

## Algoritmos (teoría corta)

| Método | Idea | Pega |
|---|---|---|
| **Penalización exterior cuadrática** | mín f + ρ·P(x), P = Σ max{0, g~i~}^2^ + Σ h~j~^2^, con ρ → ∞ | Solo llega al óptimo con ρ → ∞; hessiana mal condicionada |
| **Penalización absoluta** | P = Σ max{0, g~i~} + Σ \|h~j~\| | Exacta con ρ finito (mayor que los multiplicadores), pero no derivable |
| **Lagrangiano aumentado** | f + Σ v~j~h~j~ + (ρ/2) Σ h~j~^2^, actualizando v ← v + ρh(x) | Llega al óptimo con ρ **finito** y es derivable |

---

## Resumen para el examen

0. **Forma estándar**: mín, g ≤ 0 (las "≥" restando), h = 0, **cotas incluidas**.
1. **Tabla de gradientes**.
2. **Factibilidad** de cada punto en todas las restricciones; anota las **activas**. Infactible ⇒ no es KKT.
3. **LICQ**: gradientes activos (+ igualdades) linealmente independientes.
4. **Sistema** ∇F + Σ~activas~ u~i~∇g~i~ + Σ v~j~∇h~j~ = 0 (inactivas con u = 0).
5. **Signos**: todos u ≥ 0 ⇒ KKT (v libre).
6. **Global**: si es **convexo**, KKT ⇒ global. Si no, compara valores con otros puntos factibles.
7. **Cotas**: al maximizar, punto factible = cota inferior; al minimizar, superior.
8. **Sensibilidad**: Δf ≈ u~i~ · Δ (mejora al relajar, empeora al endurecer). Di que es una **estimación local**.

## Preguntas

**1. ¿Por qué hay que pasar a mínimo si el problema es de máximo?**

Porque el teorema está escrito para mínimo con g ≤ 0, y entonces los signos son u ≥ 0. Si lo haces con el máximo directamente, los signos cambian y es muy fácil equivocarse. Es la misma idea que en el símplex.

**2. ¿Qué hago con las restricciones inactivas?**

Su multiplicador es 0 (holguras complementarias): no aparecen en el sistema.

**3. ¿Y si el multiplicador de una igualdad sale negativo?**

No pasa nada: los v~j~ son **libres**. Solo los u~i~ (desigualdades) tienen que ser ≥ 0.

**4. Si un punto es KKT, ¿ya es el óptimo?**

Solo si el problema es **convexo**. Si no, es un candidato: compara su valor con el de otros puntos factibles (si otro es mejor, no es global).

**5. ¿Qué significa u~i~ = 0 en una restricción activa?**

Que relajarla no mejora el objetivo en primera aproximación: la restricción "toca" pero no molesta (caso degenerado).

**6. ¿Cómo sé si al cambiar b relajo o endurezco?**

Con la restricción en la forma g(x) ≤ b: subir b **relaja** (más puntos factibles) y bajar b **endurece**. Para una "≥" como y ≥ 4, subir el 4 a 5 **endurece**.

**7. ¿Qué es un punto "interior"?**

Uno que no satura ninguna desigualdad. Si hay igualdades, en sentido estricto no hay interior: se dice "no satura ninguna desigualdad".
