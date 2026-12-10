# TEMA 4 — Programación entera: ramificación y acotación y modelado con binarias

Mismo formato que los apuntes del Tema 3. No salió en el examen pasado, pero tiene boletín propio (PLyEntera) y es candidato claro a caer como **B&B a mano** o **modelado con binarias**.

## 0. Qué es y por qué es más difícil

Un **problema de programación lineal entera (PLE)** es un PL en el que (algunas o todas) las variables tienen que ser enteras:

```
mín  cx
s.a. Ax = b,  x ≥ 0,  x entero
```

Si solo algunas son enteras, es **entera mixta**. Si son 0/1, son **binarias**.

**¿Por qué es más difícil?** La PL está en la clase P (se resuelve en tiempo polinomial). La PLE es **NP-dura**. La razón es que se pierde la **convexidad**: la región factible son puntos sueltos, así que ya no basta con ir de vértice en vértice.

**Redondear no sirve.** Ejemplo de clase:

```
mín  -5x1 - 8x2
s.a.  x1 +  x2 ≤ 6
     5x1 + 9x2 ≤ 45,   x ≥ 0 entero
```

| Punto | Qué es | z |
|---|---|---|
| (2,25; 3,75) | Óptimo de la relajación (sin exigir enteros) | −41,25 |
| (2, 4) | Redondeo | **Infactible** (10 + 36 = 46 > 45) |
| (2, 3) | Redondeo hacia abajo | −34 |
| **(0, 5)** | **Óptimo entero de verdad** | **−40** |

El óptimo entero está lejos de la solución relajada.

**Relajación lineal = quitar la condición de entero.** Al **minimizar**:

- el óptimo de la relajación es una **cota inferior (LB)** del óptimo entero (quitar una restricción solo puede mejorar);
- cualquier punto entero factible es una **cota superior (UB)**;
- la diferencia (UB − LB)/LB es el *gap*: lo máximo que puedes estar lejos del óptimo.

(Al **maximizar**, al revés: la relajación da la cota **superior**.)

---

## PARTE 1: RAMIFICACIÓN Y ACOTACIÓN (B&B)

### El algoritmo del curso (minimizar)

**Inicialización**: LB = −∞, UB = +∞, lista L = {1} (el problema relajado L~1~, con potencial −∞), x~best~ = ninguno.

**Paso 1** (repetir):

1. **Elegir** de L el subproblema con **mejor potencial** (el menor LB~j~); si hay empate, el de **menor índice**. Se saca de L y se resuelve su relajación.
2. Según el resultado:

| Resultado de la relajación | Qué se hace |
|---|---|
| Infactible | Se descarta (poda por infactibilidad) |
| z̄ ≥ UB | Se descarta (**poda por cota**): esa rama no puede mejorar |
| x̄ entera y z̄ < UB | **Nueva mejor solución**: UB = z̄, x~best~ = x̄. Se podan los de L con potencial ≥ UB |
| x̄ no entera y z̄ < UB | **Se ramifica** en la variable más alejada de ser entera (parte fraccionaria más cerca de 0,5; empate → menor índice): un hijo con x~i~ ≤ ⌊x̄~i~⌋ y otro con x~i~ ≥ ⌈x̄~i~⌉. Los dos heredan potencial z̄ |

**Paso 2**: LB = menor potencial de L. Si L está vacía o LB = UB, **fin**: x~best~ es el óptimo. Si no, volver al Paso 1.

### Ejemplo principal: Boletín PLyEntera 1

```
mín  -x1 - x2
s.a. -2x1 + 5x2 ≤ 10
      2x1 +  x2 ≤ 8
      x ≥ 0, entero
```

(Equivale a máx x~1~ + x~2~.)

**L~1~ (relajación).** Se resuelve gráficamente: el óptimo está en el corte de las dos rectas.

- De la segunda, x~2~ = 8 − 2x~1~. Sustituyendo en la primera: −2x~1~ + 40 − 10x~1~ = 10 ⇒ x~1~ = 2,5 y x~2~ = 3.
- **x̄ = (2,5; 3), z̄ = −5,5.** No es entera: LB = −5,5.
- Solo x~1~ es fraccionaria ⇒ se ramifica en x~1~:
  - L~2~: añade x~1~ ≤ 2 (potencial −5,5)
  - L~3~: añade x~1~ ≥ 3 (potencial −5,5)

**L~2~** (empate de potencial → menor índice). Región anterior cortada por x~1~ ≤ 2.

- Con x~1~ = 2, la primera restricción da 5x~2~ ≤ 14 ⇒ x~2~ ≤ 2,8.
- **x̄ = (2; 2,8), z̄ = −4,8.** No es entera ⇒ se ramifica en x~2~:
  - L~4~: x~2~ ≤ 2 (potencial −4,8)
  - L~5~: x~2~ ≥ 3 (potencial −4,8)

**L~3~** (ahora es el de mejor potencial, −5,5). Región cortada por x~1~ ≥ 3.

- Con x~1~ = 3, la segunda restricción da x~2~ ≤ 2.
- **x̄ = (3, 2), z̄ = −5. ¡Es entera!** ⇒ **UB = −5**, x~best~ = (3, 2).
- **Poda**: L~4~ y L~5~ tienen potencial −4,8 ≥ −5 = UB ⇒ se eliminan (ninguna solución de esas ramas puede bajar de −4,8).

L queda vacía ⇒ **fin. Óptimo entero (3, 2), z = −5** (máx x~1~ + x~2~ = 5).

```
            L1: (2.5, 3), z=-5.5
           x1<=2 /        \ x1>=3
   L2: (2, 2.8), z=-4.8    L3: (3, 2), z=-5  -> UB=-5 (entera)
   x2<=2 /   \ x2>=3
     L4       L5     -> podados (potencial -4.8 >= UB=-5)
```

**Cómo presentarlo en el examen**: dibuja el árbol y, en cada nodo, escribe: número, restricción añadida, x̄, z̄, potencial y qué se hace (ramificar / podar / actualizar UB). Si piden "resolver gráficamente", dibuja la región de cada subproblema (la del padre cortada por la nueva cota).

---

## PARTE 2: MODELAR CON VARIABLES BINARIAS

### La tabla que hay que saberse

| Situación | Formulación (y binaria) |
|---|---|
| Proyecto j solo si se hace k | x~j~ ≤ x~k~ |
| Como mucho uno de {1, 2, 3} | x~1~ + x~2~ + x~3~ ≤ 1 |
| Exactamente uno | x~1~ + x~2~ + x~3~ = 1 |
| **Producción 0 o entre l y u** | l·y ≤ x ≤ u·y |
| **Coste fijo** f si x > 0 | Objetivo: f·y + c·x; restricción x ≤ M·y |
| x solo puede valer v~1~, …, v~l~ | x = Σ v~i~y~i~, con Σ y~i~ = 1 |
| **Al menos una** de dos restricciones | g~1~(x) ≤ b~1~ + M·y y g~2~(x) ≤ b~2~ + M(1 − y) |
| **Al menos k de m** restricciones | g~i~(x) ≤ b~i~ + M·y~i~ (i = 1..m), con Σ y~i~ = m − k |
| **Si f(x) > 0, entonces g(x) ≥ 0** | f(x) ≤ M(1 − y) y −g(x) ≤ M·y |

### Receta para modelar

1. Define con palabras qué significa **y = 1** (por ejemplo, "se abre la planta").
2. Traduce cada frase lógica con la tabla.
3. **Comprueba los dos casos**, y = 0 e y = 1: ¿queda la restricción que quieres?
4. M tiene que ser una **cota válida** (lo bastante grande para no recortar soluciones buenas, pero no absurda).

### Ejemplo principal: "La fiesta" (transparencias)

Variables binarias J, P, M, L, G (1 si la persona asiste). Beneficios 120, 500, 200, 100, 250.

```
máx 120J + 500P + 200M + 100L + 250G
```

| Frase | Restricción | Comprobación |
|---|---|---|
| "Juan no asistirá a menos que asista Luis" | J ≤ L | Si L = 0, fuerza J = 0 ✓ |
| "Juan no asistirá si Pedro y María asisten los dos" | J + P + M ≤ 2 | Si P = M = 1, fuerza J = 0 ✓ |
| "Pedro no se lleva bien con Gloria" | P + G ≤ 1 | No pueden ir los dos ✓ |
| "Pedro no asistirá a menos que María y Luis asistan juntos" | P ≤ M y P ≤ L | Si falta M o L, fuerza P = 0 ✓ |

**Óptimo: Pedro, María y Luis, beneficio 800.** (Con Gloria en vez de Pedro: G + M + L + J = 250 + 200 + 100 + 120 = 670 < 800.)

### Ejemplo: coste fijo

"Fabricar el producto j cuesta 50 € por unidad más 1000 € de puesta en marcha si se fabrica algo; capacidad 200 unidades."

- y~j~ = 1 si se fabrica el producto j.
- Objetivo: … + 50x~j~ + 1000y~j~.
- Restricción: x~j~ ≤ 200·y~j~ (aquí M = 200 es la capacidad: la cota natural).
- Comprobación: si y~j~ = 0, obliga a x~j~ = 0; si y~j~ = 1, permite hasta 200 pagando el fijo ✓.

### Ejemplo: turnos con inicio (Boletín PLyEntera 3, oficina de correos)

Cada trabajador hace 5 días seguidos y descansa 2. Demanda mínima por día.

1. **Variable**: x~i~ = trabajadores que **empiezan** el día i (i = 1 lunes, …, 7 domingo), enteros ≥ 0. (La clave es elegir "empiezan", no "trabajan".)
2. **Restricción del día j**: trabajan los que empezaron j, j − 1, …, j − 4 (cíclico). Lunes: x~1~ + x~7~ + x~6~ + x~5~ + x~4~ ≥ 17.
3. **Objetivo**: mín Σ x~i~.

Resultado: **23 trabajadores**. Con 4 días de trabajo y 3 de descanso: **27**.

### Ejemplo: cubrimiento (Boletín PLyEntera 9, estaciones de bomberos)

- y~j~ = 1 si se construye en U~j~.
- Cada ubicación i tiene que quedar a ≤ 15 min de alguna estación: la suma de las y~j~ de las ubicaciones j con t(i, j) ≤ 15 tiene que ser ≥ 1. Por ejemplo, U~1~: y~1~ + y~2~ ≥ 1.
- Objetivo: mín Σ y~j~. **Óptimo: 2 estaciones** (por ejemplo, U~2~ y U~4~).

### Problemas clásicos (para reconocerlos)

| Problema | Forma |
|---|---|
| Gestión de capital | máx cx, Ax ≤ b, x binaria |
| **Mochila** | una sola restricción Σ p~j~x~j~ ≤ P, x binaria |
| Localización | mín Σ c~ij~x~ij~ + Σ f~i~y~i~, con Σ~i~ x~ij~ = d~j~ y Σ~j~ x~ij~ ≤ (Σ d~j~)·y~i~ |

---

## Resumen para el examen

1. **Redondear no sirve**: el óptimo entero puede estar lejos.
2. **Al minimizar**: relajación = cota **inferior**; punto entero factible = cota **superior**.
3. **B&B**: elegir el mejor potencial (empate → menor índice) → resolver → podar (infactible / z̄ ≥ UB) o actualizar UB (entera) o ramificar (variable más cercana a ,5) → parar cuando L esté vacía o LB = UB.
4. **Cada hijo hereda el z̄ del padre como potencial.** Al actualizar UB, poda todo lo que tenga potencial ≥ UB.
5. **Binarias**: define y = 1 con palabras, usa la tabla, comprueba y = 0 e y = 1.

## Preguntas

**1. En B&B, ¿por qué elijo el nodo de mejor potencial y no el último que he creado?**

Es la regla del curso ("mejor potencial", con empate al menor índice). Tiende a subir LB rápido. Otras estrategias (en profundidad) encuentran antes soluciones enteras, pero en el examen usa la de los apuntes.

**2. Si un nodo da z̄ = −38 y ya tengo UB = −40, ¿qué hago?**

Podar por cota: −38 ≥ −40, así que nada de esa rama puede bajar de −38, que es peor que lo que ya tienes.

**3. ¿Cuándo puedo resolver un problema entero como si fuera lineal?**

Cuando la matriz es **totalmente unimodular** y b es entero: todas las soluciones básicas salen enteras. Pasa en los problemas de redes (Tema 5): transporte, asignación, camino más corto.

**4. ¿Cómo modelo "se deben cumplir al menos 2 de estas 3 restricciones"?**

g~i~(x) ≤ b~i~ + M·y~i~ para i = 1, 2, 3, con y~1~ + y~2~ + y~3~ = 1 (se puede "desactivar" exactamente una).

**5. ¿Qué M pongo?**

Una cota válida del lado izquierdo: lo justo para que, con y activa, la restricción deje de limitar. Si M es demasiado pequeña, recortas soluciones; si es enorme, la relajación es mala y el algoritmo va más lento.

**6. En un problema mixto, ¿en qué variables ramifico?**

Solo en las que tienen que ser enteras.
