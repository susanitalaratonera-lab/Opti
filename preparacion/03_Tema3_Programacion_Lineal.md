# Tema 3 — Programación lineal ⭐⭐⭐ (≈ 50 % del examen)

## 1. Qué cae y cómo

En el examen pasado, las preguntas 1, 2 y 3 (≈ 5 puntos):

- **Teoría**: definiciones (holgura, primal, dual) y el enunciado de las holguras complementarias.
- **Resolución gráfica** de un PL con 2 variables.
- **Tabla del símplex**:
  - completarla;
  - decidir si es óptima y, si no, iterar;
  - dar $B$ y $B^{-1}$;
  - escribir el dual, leer su óptimo de la tabla y comprobar las holguras complementarias;
  - **análisis de sensibilidad** (cambio de un coste o de un lado derecho).

Es obligatorio dominar el **símplex con tabla a mano**, el **método de la M grande**, la **construcción del dual** y la **sensibilidad**.

## 2. Teoría imprescindible

### 2.1 Formulación
- $\min\ c^Tx$ s.a. $Ax\le b$, $x\ge0$, con $c\in\mathbb R^n$, $A\in\mathbb R^{m\times n}$ y $b\in\mathbb R^m$.
- **Supuestos de la PL**:
  - **proporcionalidad**: no hay economías de escala ni costes fijos;
  - **aditividad**: no hay interacciones entre variables;
  - **divisibilidad**: las variables pueden ser fraccionarias;
  - **determinismo**: $c$, $A$ y $b$ se conocen con exactitud.

  Los costes fijos y la indivisibilidad se modelan con variables enteras (Tema 4).
- **Relevancia**: se resuelve en tiempo polinomial, se aplica a muchísimos problemas y se usa como herramienta dentro de otros métodos (por ejemplo, las relajaciones en entera).

### 2.2 Transformaciones equivalentes
- $\max cx=-\min(-cx)$.
- "$\le$" ↔ "$\ge$": se multiplica la restricción por $-1$.
- Una igualdad equivale a dos desigualdades ($\le$ y $\ge$).
- $\sum a_{ij}x_j\le b_i$ se convierte en $\sum a_{ij}x_j+x^s_i=b_i$ (**holgura**); $\sum a_{ij}x_j\ge b_i$ se convierte en $\sum a_{ij}x_j-x^s_i=b_i$ (**exceso**). En ambos casos, $x^s_i\ge0$.
- Una variable libre se escribe como $x_j=x_j'-x_j''$, con $x_j',x_j''\ge0$.
- **Forma estándar**: todas las restricciones son igualdades y todas las variables son $\ge0$.
- **Forma canónica**: si se minimiza, todas las restricciones son $\ge$; si se maximiza, todas son $\le$. Las variables, $\ge0$.

### 2.3 Propiedades
- El conjunto de óptimos es **convexo**.
- Hay **4 posibilidades**: (i) óptimo único, que está en un vértice; (ii) infinitos óptimos (un conjunto convexo, por ejemplo una arista); (iii) no acotado; (iv) infactible.
- **Proposición 2.4** (región factible no vacía): (i) si hay óptimo finito, al menos un **punto extremo** es óptimo; (ii) hay óptimo finito ⇔ **no existe ninguna dirección extrema $d$ con $cd<0$**. Se demuestra con Carathéodory.

### 2.4 Soluciones básicas
Forma estándar: $Ax=b$, $x\ge0$, con $A$ de rango $m$ y $n>m$.

- En todo punto extremo, al menos $n-m$ variables valen 0.
- Se escribe $A=[B\,|\,N]$, con $B$ de tamaño $m\times m$ e invertible (la **base**). La **solución básica** es $x_B=B^{-1}b$, $x_N=0$.
- Si además $x_B\ge0$, es una **solución básica factible** (SBF).
- Si alguna $x_B$ vale 0, la solución es **degenerada**.
- **Teorema 2.2**: SBF ⇔ punto extremo. A cada base le corresponde un único punto extremo; a un punto extremo le pueden corresponder varias bases (degeneración).
- **Algoritmo enumerativo**: probar las $\binom{n}{m}$ bases. Tiene tres problemas: es exponencial, calcula una inversa por base y falla si el problema es no acotado. El símplex los resuelve.

### 2.5 Fundamentos del símplex
- Se define $y^j=B^{-1}A_{c_j}$, la columna $j$ expresada en la base, y $z_j=c_B^TB^{-1}A_{c_j}=c_B^Ty^j$.
- Entonces $z=z_B-\sum_{j\in N}(z_j-c_j)x_j$. Por tanto:
  - si **todos los $z_j-c_j\le0$**, la solución es **óptima** (estamos minimizando);
  - si algún $z_k-c_k>0$, la variable $k$ es candidata a entrar. Al aumentarla, $z$ baja a razón $z_k-c_k$ por unidad;
  - si $z_k-c_k>0$ e $y^k\le0$ (ninguna componente positiva), **el problema es no acotado**;
  - a $c_j-z_j$ se le llama **coste reducido**.
- **Criterio de entrada (Dantzig)**: el mayor $z_k-c_k>0$.
- **Criterio de salida**: $\min\{\bar b_i/y_{ik}: y_{ik}>0\}$, la primera básica que llega a 0.
- **Convergencia (Teorema 2.3)**: sin degeneración, el símplex termina en un número finito de pasos, porque la función objetivo baja estrictamente en cada iteración y no se repiten vértices.
- **Ciclado**: con degeneración puede visitar varias bases del mismo vértice sin avanzar. Se evita con reglas anticiclado (lexicográfica, Bland) o perturbando el problema.
- **Eficiencia**: en el peor caso es exponencial (cubo de Klee-Minty); en promedio va muy bien. Karmarkar (punto interior) es polinomial.
- **Óptimos múltiples**: si en la tabla óptima hay una **no básica con $z_j-c_j=0$**, al meterla en la base se obtiene otro óptimo.

### 2.6 Solución inicial: método de la M grande
- **Caso fácil**: $b\ge0$ y todas las restricciones son "$\le$". Las holguras forman $B=I$ y se parte de $x_B=b$.
- **Caso general**: en las restricciones "$\ge$" o "=" se añade una **variable artificial** $x^a_i\ge0$ con coste **$+M$** (penalización enorme, al minimizar).
  - Las artificiales **amplían artificialmente** la región factible; no son holguras.
  - $x$ es factible en el original ⇔ todas las artificiales valen 0.
  - Si en el óptimo queda alguna artificial distinta de 0, **el problema original es infactible**.
  - Alternativa: el método de las dos fases.

### 2.7 Tabla del símplex y pivotado

| | $x_B$ | $x_N$ | $\bar z$ |
|---|---|---|---|
| $z_j-c_j$ | $0$ | $c_B^TB^{-1}N-c_N$ | $c_B^TB^{-1}b$ |
| $x_B$ ($c_B$) | $I$ | $B^{-1}N$ | $B^{-1}b$ |

**Pivotado** (entra $k$, sale la fila $r$, pivote $y_{rk}$):
- la fila del pivote se divide por $y_{rk}$;
- el resto de filas, incluida la de $z_j-c_j$, se actualiza con la "regla del rectángulo": $\text{elem}\leftarrow\text{elem}-\dfrac{(\text{elem en la col. }k)\cdot(\text{elem en la fila }r)}{y_{rk}}$.

> **Bajo las columnas que en la tabla inicial formaban la identidad siempre aparece $B^{-1}$.**

### 2.8 Dualidad

**Tabla de construcción del dual** (primal de MINIMIZAR):

| Primal (min $c^Tx$) | Dual (max $\pi^Tb$) |
|---|---|
| restricción $i$: $\ge b_i$ | $\pi_i\ge0$ |
| restricción $i$: $\le b_i$ | $\pi_i\le0$ |
| restricción $i$: $= b_i$ | $\pi_i$ libre |
| $x_j\ge0$ | restricción $j$: $\pi^TA_{c_j}\le c_j$ |
| $x_j\le0$ | restricción $j$: $\pi^TA_{c_j}\ge c_j$ |
| $x_j$ libre | restricción $j$: $\pi^TA_{c_j}=c_j$ |

Primal de **MAXIMIZAR** (se lee la tabla de derecha a izquierda):

| Primal (max $c^Tx$) | Dual (min $y^Tb$) |
|---|---|
| $\le b_i$ | $y_i\ge0$ |
| $\ge b_i$ | $y_i\le0$ |
| $=b_i$ | $y_i$ libre |
| $x_j\ge0$ | $y^TA_{c_j}\ge c_j$ |
| $x_j\le0$ | $y^TA_{c_j}\le c_j$ |
| $x_j$ libre | $y^TA_{c_j}=c_j$ |

Regla mnemotécnica: el **caso natural** (min con "$\ge$", o max con "$\le$") da variables duales $\ge0$. Cada restricción del primal da una variable del dual; cada variable del primal, una restricción del dual; $A$ pasa a $A^T$, y $b$ y $c$ intercambian sus papeles. **El dual del dual es el primal.**

**Resultados** (primal $\min c^Tx$, $Ax\ge b$, $x\ge0$; dual $\max \pi^Tb$, $A^T\pi\le c$, $\pi\ge0$):
- **Dualidad débil (Prop. 2.7)**: para $x$ y $\pi$ factibles, $c^Tx\ge\pi^Tb$. Demostración: $c^Tx\ge(\pi^TA)x=\pi^T(Ax)\ge\pi^Tb$.
- **Corolario 2.1**: si $c^Tx=\pi^Tb$ con ambas factibles, las dos son óptimas.
- **Corolario 2.2**: si uno es no acotado, el otro es infactible.
- **Dualidad fuerte (Prop. 2.8)**: si uno tiene óptimo finito, los dos lo tienen y los valores coinciden.
- **Prop. 2.9**: si $B$ es la base óptima del primal, $\bar\pi=c_B^TB^{-1}$ es óptimo del dual.
- **Holguras complementarias (Teorema 2.4)**: $x$ y $\pi$ factibles son óptimas ⇔ $\pi_i(A_{f_i}x-b_i)=0$ para todo $i$ y $(c_j-\pi^TA_{c_j})x_j=0$ para todo $j$.

Posibilidades para el par primal–dual:

| Primal \ Dual | Óptimo finito | No acotado | Infactible |
|---|---|---|---|
| Óptimo finito | ✓ | ✗ | ✗ |
| No acotado | ✗ | ✗ | ✓ |
| Infactible | ✗ | ✓ | ✓ |

**Interpretación económica**: $\partial\bar z/\partial b_i=\bar\pi_i$ (**precio sombra**), que es el valor marginal del recurso $i$. Ejemplo de la dieta: el dual es un farmacéutico que fija precios de nutrientes "competitivos" ($\sum_i\pi_ia_{ik}\le c_k$) y maximiza sus ingresos.

**Leer el dual en la tabla óptima**:
- Con restricciones "$\le$" (holguras), $\bar\pi_i$ es el $z_j-c_j$ de la holgura $i$.
- Con artificiales, $\bar\pi_i$ es el $z_j-c_j$ de la artificial **sin el término en $M$**.
- En general, $\bar\pi=c_B^TB^{-1}$, con $B^{-1}$ leída bajo las columnas de la identidad inicial.

### 2.9 Análisis de sensibilidad (con la tabla óptima)

| Cambio | ¿Afecta a la factibilidad? | ¿Afecta a la optimalidad? | Cómo se estudia |
|---|---|---|---|
| $c_j$ de una **no básica** | No | Solo su propio $z_j-c_j$ | Se mantiene óptima mientras $z_j-c_j=c_B^Ty^j-c_j\le0$. Rango: $c_j\ge c_B^Ty^j$ |
| $c_j$ de una **básica** | No | Los $z_k-c_k$ de **todas** las no básicas | Se pone $c_j$ como incógnita en $c_B$ y se exige $z_k-c_k\le0$ para cada no básica $k$. $\Delta\bar z=\Delta c_j\cdot\bar x_j$ |
| $b_i$ | Sí ($x_B=B^{-1}b$) | No (los $z_j-c_j$ no cambian) | $x_B+\Delta b_i\,(B^{-1})_{\cdot i}\ge0$ da el rango de $\Delta b_i$. Dentro del rango, $\Delta\bar z=\bar\pi_i\Delta b_i$ |
| Entradas de $A$ | — | — | No entra en la asignatura |

Resumen: **un cambio en los costes puede hacer perder la optimalidad, nunca la factibilidad; un cambio en los lados derechos puede hacer perder la factibilidad, nunca la optimalidad.**

## 3. Recetas

### Receta símplex con tabla (de principio a fin)
1. Pasar a **min**, poner $b\ge0$ (multiplicando filas por $-1$ si hace falta) y escribir la forma estándar con holguras, excesos y artificiales (coste $M$).
2. **Tabla 0**: base = holguras de las "$\le$" + artificiales. Calcular $z_j-c_j=c_B^Ty^j-c_j$; **ojo: con artificiales en la base, la fila de $z_j-c_j$ tiene términos en $M$**.
3. ¿Todos los $z_j-c_j\le0$? Si sí, **es óptima** (comparando primero el coeficiente de $M$ y después el número). Si no, entra el mayor positivo.
4. Si la columna que entra no tiene ningún $y_{ik}>0$, el problema es **no acotado**. Si tiene alguno, sale la fila con menor $\bar b_i/y_{ik}$ entre los $y_{ik}>0$.
5. Pivotar y volver al paso 3.
6. En el óptimo: leer $x$ y $z$ (**y deshacer el cambio de signo si el problema era de maximizar**). Si queda alguna artificial distinta de 0, el problema es infactible. Si alguna no básica tiene $z_j-c_j=0$, hay óptimos múltiples.

### Receta "completa la tabla" (como en el examen)
1. $B^{-1}$ está bajo las columnas de la base inicial.
2. Para cada columna que falte: $y^j=B^{-1}A_{c_j}$.
3. $z_j-c_j=c_B^Ty^j-c_j$ (las básicas dan 0), $\bar x_B=B^{-1}b$ y $\bar z=c_B^T\bar x_B$.
4. Comprobar la optimalidad con los signos de $z_j-c_j$.

## 4. Ejercicios resueltos (verificados)

### 4.1 Examen pasado, P3
[Ver la solución completa](EXAMEN_curso_pasado_RESUELTO.md#pregunta-3-275-puntos--tabla-del-símplex). Extra de sensibilidad con la misma tabla:

- **Rango de $b_1$ (papel)**: $(10,25,30)+\Delta(1/6,-1/8,-1/4)\ge0$.
  - $10+\Delta/6\ge0$ da $\Delta\ge-60$;
  - $25-\Delta/8\ge0$ da $\Delta\le200$;
  - $30-\Delta/4\ge0$ da $\Delta\le120$.

  Por tanto, $b_1\in[260,440]$. Dentro de ese rango, cada unidad de papel cambia $z$ en $\pi_1=-1/2$ (el beneficio sube 0,5 €).
- **Rango de $c_3$** (no básica): $z_3-c_3=-1$, así que se mantiene óptima mientras $c_3\ge-7$ (beneficio de las cartas $\le7$ €).

### 4.2 Boletín PLE 13 — símplex, $B^{-1}$, dual y cota (con óptimos múltiples)
$\max 2x_1+x_2-x_3$ s.a. $x_1+x_2+2x_3\le6$, $2x_1+4x_2-x_3\le4$, $x\ge0$.

Se pasa a $\min -2x_1-x_2+x_3$ con holguras $s_4,s_5$.

**Tabla 0**:

| | $x_1$ | $x_2$ | $x_3$ | $s_4$ | $s_5$ | $\bar b$ |
|---|---|---|---|---|---|---|
| $z_j-c_j$ | **2** | 1 | −1 | 0 | 0 | 0 |
| $s_4$ (0) | 1 | 1 | 2 | 1 | 0 | 6 |
| $s_5$ (0) | **2** | 4 | −1 | 0 | 1 | 4 |

Entra $x_1$ (mayor, 2). Cocientes: $6/1=6$ y $4/2=2$, así que sale $s_5$. Pivote 2.

**Tabla 1** (óptima):

| | $x_1$ | $x_2$ | $x_3$ | $s_4$ | $s_5$ | $\bar b$ |
|---|---|---|---|---|---|---|
| $z_j-c_j$ | 0 | −3 | **0** | 0 | −1 | −4 |
| $s_4$ (0) | 0 | −1 | 5/2 | 1 | −1/2 | 4 |
| $x_1$ (−2) | 1 | 2 | −1/2 | 0 | 1/2 | 2 |

Todos los $z_j-c_j\le0$: **es óptima**. $x=(2,0,0)$, $\min=-4$, así que **$\max=4$**.

- **Óptimos múltiples**: $x_3$ es no básica con $z_3-c_3=0$. Si entra $x_3$ (sale $s_4$, cociente $4/(5/2)=8/5$), se obtiene $x=(2{,}8,\ 0,\ 1{,}6)$, también con valor 4. Todo el segmento entre ambos puntos es óptimo.
- **$B$ y $B^{-1}$** (base $s_4,x_1$): $B=\begin{pmatrix}1&1\\0&2\end{pmatrix}$ y $B^{-1}=\begin{pmatrix}1&-1/2\\0&1/2\end{pmatrix}$ (bajo las columnas $s_4,s_5$).
- **Dual** del problema de maximizar: $\min 6y_1+4y_2$ s.a. $y_1+2y_2\ge2$, $y_1+4y_2\ge1$, $2y_1-y_2\ge-1$, $y\ge0$.
  - Óptimo: $\bar\pi=c_B^TB^{-1}=(0,-1)$ (los $z_j-c_j$ de las holguras), así que $y=-\bar\pi=(0,1)$, con valor $4$ ✓.
  - Interpretación: la restricción 1 no se satura (sobran 4), así que su precio es 0. Cada unidad más del recurso 2 aumenta el máximo en 1.
- **Cota superior con el dual** (dualidad débil): se multiplica la restricción 2 por $y_2=1$ y la 1 por $y_1=0$. Para todo $x\ge0$ factible,
  $$2x_1+x_2-x_3\ \le\ 2x_1+4x_2-x_3\ \le\ 4,$$
  porque coeficiente a coeficiente $2\le2$, $1\le4$, $-1\le-1$. Por tanto, **$2x_1+x_2-x_3\le4$** es la cota.

### 4.3 Boletín PLE 11 — método de la M grande y dual
$\max 2x_1+x_2+x_3$ s.a. $2x_1-x_3\ge3$, $x_1+2x_2+x_3\le6$, $3x_1+2x_2\le6$, $x\ge0$.

Se pasa a $\min -2x_1-x_2-x_3$. Variables: exceso $s_4$, artificial $a_7$ (coste $M$) y holguras $s_5,s_6$.

**Tabla 0** (base $a_7,s_5,s_6$):

| | $x_1$ | $x_2$ | $x_3$ | $s_4$ | $s_5$ | $s_6$ | $a_7$ | $\bar b$ |
|---|---|---|---|---|---|---|---|---|
| $z_j-c_j$ | **2M+2** | 1 | −M+1 | −M | 0 | 0 | 0 | 3M |
| $a_7$ (M) | **2** | 0 | −1 | −1 | 0 | 0 | 1 | 3 |
| $s_5$ (0) | 1 | 2 | 1 | 0 | 1 | 0 | 0 | 6 |
| $s_6$ (0) | 3 | 2 | 0 | 0 | 0 | 1 | 0 | 6 |

Entra $x_1$. Cocientes: $3/2$, $6$ y $2$, así que sale $a_7$.

**Tabla 1**:

| | $x_1$ | $x_2$ | $x_3$ | $s_4$ | $s_5$ | $s_6$ | $a_7$ | $\bar b$ |
|---|---|---|---|---|---|---|---|---|
| $z_j-c_j$ | 0 | 1 | **2** | 1 | 0 | 0 | −M−1 | −3 |
| $x_1$ (−2) | 1 | 0 | −1/2 | −1/2 | 0 | 0 | 1/2 | 3/2 |
| $s_5$ (0) | 0 | 2 | 3/2 | 1/2 | 1 | 0 | −1/2 | 9/2 |
| $s_6$ (0) | 0 | 2 | **3/2** | 3/2 | 0 | 1 | −3/2 | 3/2 |

Entra $x_3$ (mayor, 2). Cocientes: $(9/2)/(3/2)=3$ y $(3/2)/(3/2)=1$, así que sale $s_6$.

**Tabla 2** (óptima):

| | $x_1$ | $x_2$ | $x_3$ | $s_4$ | $s_5$ | $s_6$ | $a_7$ | $\bar b$ |
|---|---|---|---|---|---|---|---|---|
| $z_j-c_j$ | 0 | −5/3 | 0 | −1 | 0 | −4/3 | −M+1 | −5 |
| $x_1$ (−2) | 1 | 2/3 | 0 | 0 | 0 | 1/3 | 0 | 2 |
| $s_5$ (0) | 0 | 0 | 0 | −1 | 1 | −1 | 1 | 3 |
| $x_3$ (−1) | 0 | 4/3 | 1 | 1 | 0 | 2/3 | −1 | 1 |

**Óptimo: $x=(2,0,1)$, $\max=5$.**

- **Dual del problema de max**: $\min 3y_1+6y_2+6y_3$ s.a. $2y_1+y_2+3y_3\ge2$, $2y_2+2y_3\ge1$, $-y_1+y_2\ge1$, con **$y_1\le0$** (restricción "$\ge$" en un max), $y_2,y_3\ge0$.
- De la tabla (forma min), $\bar\pi=(1,0,-4/3)$: el $1$ sale de la artificial sin el término en $M$, y los otros dos de las holguras. Por tanto, $y=-\bar\pi=(-1,0,4/3)$, con valor $-3+0+8=5$ ✓.

### 4.4 Boletín PLE 1 — pastelería (M grande con "$\ge$")
$\max x+y$ s.a. $3x+4y\le120$ (piononos), $2x+6y\le150$ (pestiños), $y\ge9$.

- Tabla 0: entra $y$ y sale la artificial.
- Tabla 1: entra $x$ y sale $s_3$.
- Tabla 2: óptima. **$x=28$, $y=9$, 37 cajas.**
- Se usan $3\cdot28+4\cdot9=120$ piononos (todos) y $2\cdot28+6\cdot9=110$ pestiños (sobran 40, que es el valor de $s_4$ en la tabla).

## 5. Errores típicos
- **Signos de la optimalidad**: el curso minimiza con $z_j-c_j$; la tabla es óptima con todos $\le0$. Si lo haces maximizando, cambia todo: **no mezcles convenciones**.
- Olvidar deshacer el cambio de signo de la función objetivo (el examen pide el beneficio, $+290$).
- En el criterio de salida, incluir filas con $y_{ik}\le0$.
- Comparar mal expresiones con $M$: $-M+1<0$ y $2M-5>0$.
- Leer $B^{-1}$ en las columnas equivocadas.
- Escribir el dual con los signos de las variables mal (usa la tabla de la sección 2.8).
- Sensibilidad de un coste básico: comprobar solo una no básica. Hay que comprobarlas **todas** (también las holguras no básicas).
- Decir "precio sombra 0,5" sin interpretarlo (unidades y sentido: el beneficio sube 0,5 € por kg de papel).

## 6. Autoevaluación

<details><summary>1. ¿Qué es una solución básica degenerada? ¿Qué problema provoca?</summary>
Una solución básica con alguna variable básica igual a 0. Puede provocar ciclado del símplex.
</details>

<details><summary>2. ¿Cómo detectas en la tabla que el problema es no acotado?</summary>
Hay un $z_k-c_k>0$ cuya columna $y^k$ no tiene ninguna componente positiva.
</details>

<details><summary>3. ¿Y que hay infinitos óptimos?</summary>
En la tabla óptima, una variable no básica tiene $z_j-c_j=0$.
</details>

<details><summary>4. ¿Y que el problema es infactible (M grande)?</summary>
En la tabla óptima queda alguna artificial básica con valor $>0$.
</details>

<details><summary>5. Escribe el dual de $\min 3x_1+2x_2$ s.a. $x_1+x_2=4$, $x_1-x_2\le1$, $x_1\ge0$, $x_2$ libre.</summary>
$\max 4\pi_1+\pi_2$ s.a. $\pi_1+\pi_2\le3$ (por $x_1\ge0$), $\pi_1-\pi_2=2$ (por $x_2$ libre), $\pi_1$ libre, $\pi_2\le0$.
</details>

<details><summary>6. Enuncia la dualidad débil y demuéstrala.</summary>
$c^Tx\ge\pi^Tb$, porque $c^Tx\ge\pi^TAx\ge\pi^Tb$, usando $A^T\pi\le c$ con $x\ge0$ y $Ax\ge b$ con $\pi\ge0$.
</details>

<details><summary>7. ¿Qué cambio puede hacer perder la factibilidad: uno en $c$ o uno en $b$?</summary>
Uno en $b$, porque $x_B=B^{-1}b$.
</details>

<details><summary>8. Explica el significado económico de una holgura positiva en el óptimo y de su precio sombra.</summary>
Sobra recurso, así que una unidad más no aporta nada: el precio sombra es 0 (holguras complementarias).
</details>

## 7. Práctica recomendada (Boletín PLE)
- ⭐⭐ **13, 12, 11**: símplex completo, $B$, $B^{-1}$, dual e interpretación. Es el estilo exacto del examen.
- ⭐ 1, 2, 3, 6, 8: símplex en problemas con enunciado.
- ⭐ 14, 15, 16, 18: gráficos.
- ⭐ 17 y 20: sensibilidad e interpretación.
- 10: símplex sin tabla (cálculo explícito de $B^{-1}$, $y^j$ y $z_j-c_j$).
