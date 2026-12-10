# Examen final del curso pasado — solución comentada

> Recomendación: intenta hacerlo antes **sin mirar** (unas 3 h). Todos los números de esta solución están verificados por ordenador.

---

## Pregunta 1 (1 punto) — Teoría de PL (Tema 3)

**a) Definiciones** (problema de minimizar).

- **Variable de holgura.** Variable no negativa que se añade a una restricción de desigualdad para convertirla en igualdad (forma estándar):
  - $\sum_j a_{ij}x_j \le b_i \;\Rightarrow\; \sum_j a_{ij}x_j + x^s_i = b_i$, con $x^s_i\ge 0$;
  - $\sum_j a_{ij}x_j \ge b_i \;\Rightarrow\; \sum_j a_{ij}x_j - x^s_i = b_i$, con $x^s_i\ge 0$.

  Mide cuánto le falta a la restricción para saturarse; en el óptimo, cuánto recurso sobra. Tiene coste 0 en la función objetivo.
- **Problema primal.** Es el problema de partida. En forma canónica de minimización: $\min\, c^Tx$ s.a. $Ax\ge b$, $x\ge 0$.
- **Problema dual.** Es el problema asociado que se construye con los mismos datos:
  - hay una variable $\pi_i$ por cada restricción del primal y una restricción por cada variable del primal;
  - los lados derechos del primal son los costes del dual, y al revés;
  - la matriz es $A^T$ y se maximiza.

  Para el primal canónico: $\max\, \pi^Tb$ s.a. $A^T\pi\le c$, $\pi\ge 0$. (Conviene escribir también la tabla general de signos: ver Tema 3.)

**b) Teorema de holguras complementarias.** Sean $x$ y $\pi$ soluciones **factibles** del primal y del dual. Son **óptimas** si y solo si

$$\pi_i\,(A_{f_i}x - b_i) = 0 \quad \forall i, \qquad (c_j - \pi^TA_{c_j})\,x_j = 0 \quad \forall j.$$

Es decir: si una restricción del primal no se satura, su variable dual vale 0; si una variable del primal es positiva, su restricción dual se satura.

**Relación entre primal y dual:**

- *Dualidad débil*: para cualesquiera $x$ y $\pi$ factibles, $c^Tx \ge \pi^Tb$.
- *Dualidad fuerte*: si uno de los dos tiene óptimo finito, el otro también, y $c^T\bar x = \bar\pi^Tb$.
- Si uno es no acotado, el otro es infactible.
- El dual del dual es el primal.
- $\bar\pi = c_BB^{-1}$ son los **precios sombra**: $\partial \bar z/\partial b_i = \bar\pi_i$.

---

## Pregunta 2 (1,25 puntos) — Resolución gráfica

Restricciones: $x+2y\le 40$, $x+y\ge 5$, $3x+y\le 45$, $x,y\ge 0$.

**a) Rectas de corte y vértices.**

| Recta | Puntos de corte |
|---|---|
| $x+2y=40$ | $(0,20)$, $(40,0)$ |
| $x+y=5$ | $(0,5)$, $(5,0)$ |
| $3x+y=45$ | $(0,45)$, $(15,0)$ |

- Intersección de $x+2y=40$ y $3x+y=45$: de la primera, $x=40-2y$; sustituyendo, $120-6y+y=45$, luego $y=15$ y $x=10$.
- Para saber de qué lado de cada recta está la región, prueba el $(0,0)$: cumple las restricciones "$\le$", pero **no** cumple $x+y\ge 5$, así que la región queda por encima de esa recta.

La región factible es el **pentágono** de vértices

$$(5,0),\ (15,0),\ (10,15),\ (0,20),\ (0,5).$$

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

**b) Maximizar $f=2x-3y$.** Basta evaluar en los vértices (Proposición 2.4: si hay óptimo, se alcanza en un vértice):

| Vértice | $(5,0)$ | $(15,0)$ | $(10,15)$ | $(0,20)$ | $(0,5)$ |
|---|---|---|---|---|---|
| $f$ | 10 | **30** | −25 | −60 | −15 |

**Máximo: $f=30$ en $(15,0)$**, punto único. Las curvas de nivel $2x-3y=k$ tienen pendiente $2/3$; el gradiente $(2,-3)$ apunta hacia abajo y a la derecha, y el último punto que tocan es $(15,0)$.

---

## Pregunta 3 (2,75 puntos) — Tabla del símplex

$\min\,-9x_1-8x_2-6x_3$ s.a. $12x_1+8x_2+10x_3\le 320$, $6x_1+8x_2+4x_3\le 260$, $6x_1+6x_2+4x_3\le 240$, $x\ge0$.

Se añaden las holguras $x^s_4, x^s_5, x^s_6$. La base inicial es la identidad (columnas de las holguras).

**a) Completar la tabla.**

- $B^{-1}$ ya está en la tabla: son las columnas de $x^s_4, x^s_5, x^s_6$ (la base inicial era $I$).
- El resto se calcula con $y^j = B^{-1}A_{c_j}$, $z_j-c_j = c_B^Ty^j - c_j$ y $c_B=(-9,-8,0)$.
- Columna de $x_3$: $A_{c_3}=(10,4,4)$, luego $y^3 = (10/6-4/6,\ -10/8+1,\ -10/4-2+4) = (1,\ -1/4,\ -1/2)$.
- $z_3-c_3 = -9(1)-8(-1/4)+0 - (-6) = -9+2+6 = -1$.
- $z_4-c_4 = -9(1/6)-8(-1/8) = -3/2+1 = -1/2$.
- $z_5-c_5 = -9(-1/6)-8(1/4) = 3/2-2 = -1/2$.
- Las básicas tienen $z_j-c_j=0$, y su columna es un vector unitario.

| | $x_1$ | $x_2$ | $x_3$ | $x^s_4$ | $x^s_5$ | $x^s_6$ | $\bar x_B$ |
|---|---|---|---|---|---|---|---|
| $z_j-c_j$ | 0 | 0 | **−1** | **−1/2** | **−1/2** | 0 | −290 |
| $x_1$ ($-9$) | 1 | 0 | 1 | 1/6 | −1/6 | 0 | 10 |
| $x_2$ ($-8$) | 0 | 1 | −1/4 | −1/8 | 1/4 | 0 | 25 |
| $x^s_6$ (0) | 0 | 0 | −1/2 | −1/4 | −1/2 | 1 | 30 |

Comprobación: $\bar z = c_B\bar x_B = -9\cdot10-8\cdot25 = -290$. ✓

**¿Es óptima?** Sí: estamos minimizando y **todos los $z_j-c_j\le 0$**. La solución óptima es

$$x_1=10,\ x_2=25,\ x_3=0,\ x^s_4=x^s_5=0,\ x^s_6=30,\qquad z=-290.$$

La empresa fabrica 10 juegos de misterio y 25 de construcciones, y obtiene un **beneficio de 290 €**. Papel y plástico se agotan; sobran 30 horas.

Además, ningún $z_j-c_j$ no básico vale 0, así que el óptimo es único.

(Si los partimos desde la base inicial, se llega en 2 iteraciones: entra $x_1$ y sale $x^s_4$; después entra $x_2$ y sale $x^s_5$.)

**b) Matriz básica y su inversa.** Las variables básicas son $(x_1,x_2,x^s_6)$, y $B$ está formada por sus columnas en la matriz original:

$$B=\begin{pmatrix}12&8&0\\6&8&0\\6&6&1\end{pmatrix},\qquad B^{-1}=\begin{pmatrix}1/6&-1/6&0\\-1/8&1/4&0\\-1/4&-1/2&1\end{pmatrix}.$$

$B^{-1}$ se lee directamente bajo las columnas de las holguras. Compruébalo: $BB^{-1}=I$ y $B^{-1}b=(10,25,30)$.

**c) Holguras complementarias.**

*Dual.* El primal es de minimizar con restricciones "$\le$", así que el dual tiene variables $\pi\le 0$:

$$\max\ 320\pi_1+260\pi_2+240\pi_3\ \text{ s.a. }\ \begin{cases}12\pi_1+6\pi_2+6\pi_3\le -9\\ 8\pi_1+8\pi_2+6\pi_3\le -8\\ 10\pi_1+4\pi_2+4\pi_3\le -6\\ \pi\le 0\end{cases}$$

*Óptimo dual.* $\bar\pi = c_B^TB^{-1}$, que coincide con los $z_j-c_j$ de las holguras: $\bar\pi=(-1/2,\,-1/2,\,0)$.

- Es factible: $-6-3=-9$ ✓ (=); $-4-4=-8$ ✓ (=); $-5-2=-7\le-6$ ✓ (holgura 1).
- Su valor es $320(-1/2)+260(-1/2)=-290=\bar z$. Por dualidad fuerte, ambas soluciones son óptimas.

*Comprobación del teorema.*

| Primal | Dual | ¿Se cumple? |
|---|---|---|
| R1: $120+200=320$, saturada | $\pi_1=-1/2$ | ✓ ($\pi_1\cdot 0=0$) |
| R2: $60+200=260$, saturada | $\pi_2=-1/2$ | ✓ |
| R3: $60+150=210<240$, holgura 30 | $\pi_3=0$ | ✓ ($0\cdot 30=0$) |
| $x_1=10>0$ | restricción dual 1 saturada | ✓ |
| $x_2=25>0$ | restricción dual 2 saturada | ✓ |
| $x_3=0$ | restricción dual 3 con holgura $-6-(-7)=1$ | ✓ ($1\cdot 0=0$) |

**Se cumple.** Interpretación: cada unidad extra de papel o de plástico aumentaría el beneficio en 0,5 € (precio sombra $|\pi|=1/2$). Las horas sobran, así que valen 0.

> Si prefieres trabajar el problema como *maximizar beneficio*, el dual es $\min 320y_1+260y_2+240y_3$ con $A^Ty\ge(9,8,6)$, $y\ge0$, y su óptimo es $y=(1/2,1/2,0)$ con valor 290. Es lo mismo cambiado de signo.

**d) El juego de misterio pasa a dar 10 €** (es decir, $c_1$ pasa de $-9$ a $-10$). $x_1$ es básica, así que hay que ver si la base sigue siendo óptima. Con $c_B=(c_1,-8,0)$, se exige $z_j-c_j\le0$ para las no básicas:

- $x_3$: $c_1(1)-8(-1/4)+6 = c_1+8\le 0$, luego $c_1\le-8$;
- $x^s_4$: $c_1/6+1\le0$, luego $c_1\le-6$;
- $x^s_5$: $-c_1/6-2\le0$, luego $c_1\ge-12$.

El rango de optimalidad es $c_1\in[-12,-8]$, es decir, **beneficio entre 8 y 12 €**. Como $-10$ está dentro del rango:

- **la solución óptima no cambia** ($x=(10,25,0)$);
- solo cambia el valor: $\Delta z = \Delta c_1\cdot \bar x_1 = -1\cdot 10$, luego $z=-300$, es decir, **beneficio 300 €**.

(Un cambio de coste nunca hace perder factibilidad; solo puede hacer perder optimalidad.)

*Extra útil.* El juego de cartas se empezaría a fabricar si su beneficio superase 7 €: $z_3-c_3=-1$, y habría que bajar $c_3$ en más de 1, de $-6$ a $-7$.

---

## Pregunta 4 (1 punto)

**a) Unimodularidad (Tema 5).**

- Una matriz cuadrada entera $A\in\mathbb Z^{p\times p}$ es **unimodular** si $\det A = \pm1$.
- Una matriz $A\in\mathbb Z^{p\times q}$ es **totalmente unimodular** si toda submatriz cuadrada suya es singular (det 0) o unimodular. Es decir, todo menor vale $0$, $1$ o $-1$.

**Por qué importa en el PFCM:**

1. Si $A$ es totalmente unimodular y $b$ es entero, toda solución básica factible de $Ax=b$, $x\ge0$ es entera (Proposición 4.4 y Corolario 4.1).
2. La matriz de incidencia nodo-arco $\bar B$ de un grafo dirigido es totalmente unimodular (Proposición 4.5).
3. Por tanto, si las capacidades, cotas y flujos externos son enteros, todos los puntos extremos son enteros. Si hay óptimo, hay un óptimo entero, y el símplex lo encuentra (Proposición 4.6).

**Consecuencia:** problemas "enteros" como asignación, camino más corto o transporte con datos enteros **se resuelven como problemas lineales**, sin ramificación y acotación. Se puede sustituir $f_k\in\{0,1\}$ por $0\le f_k\le1$, y no aparecen asignaciones parciales.

**b) Reformulación lineal de la regresión $L_1$ (Tema 7).** Se introducen la parte positiva y la negativa de cada residuo, $r_i^+, r_i^-\ge0$:

$$\begin{aligned}\min_{\beta,\,r^+,\,r^-}\ & \sum_{i\in N}(r_i^+ + r_i^-)\\ \text{s.a. }\ & r_i^+ - r_i^- = y_i - \sum_{p\in P}\beta_p x_{ip} && i\in N\\ & r_i^+,\ r_i^-\ge 0,\quad \beta_p\in\mathbb R && i\in N,\ p\in P.\end{aligned}$$

Funciona porque los coeficientes son positivos: en el óptimo, una de las dos partes vale 0, y entonces $r_i^++r_i^-=|r_i|$.

*Alternativa equivalente:* $\min\sum_i e_i$ con $e_i\ge y_i-\sum_p\beta_px_{ip}$ y $e_i\ge-(y_i-\sum_p\beta_px_{ip})$.

---

## Pregunta 5 (1,5 puntos) — Redes (Tema 5)

**a) Red con flujos.**

- Cada arco $(i,j)$ lleva los parámetros $(l,u,c)=(0,\,1,\,c_{ij})$. Como los costes son $\ge0$, también valdría $(0,\infty,c_{ij})$.
- Flujos externos: $[1]$ en S (entra una unidad) y $[-1]$ en T (sale una unidad).
- **Eliminar los flujos externos:** se añade el "arco de vuelta" $T\to S$ con parámetros $(1,1,0)$, y la red queda cerrada (circulación).
- Otra opción es crear un nodo nuevo $O$ con arcos $O\to S$ $(1,1,0)$ y $T\to O$ $(1,1,0)$.

```
        (0,1,3)        (0,1,4)
   S ----------> A ----------> C
   |             |             | \
(0,1,6)       (0,1,2)       (0,1,1) (0,1,7)
   v             v             v     \
   B ------------------------> D ----> T
        (0,1,3)              (0,1,2)
   ^                                   |
   +----------- (1,1,0) "arco de vuelta" T -> S
```

**b) Formulación general del PFCM.** $MO_i$ son los arcos que salen de $i$ y $MT_i$ los que llegan a $i$:

$$\min \sum_{k\in M}c_kf_k\quad\text{s.a.}\quad \sum_{k\in MO_i}f_k-\sum_{k\in MT_i}f_k=0\ \ (i\in N),\qquad l_k\le f_k\le u_k\ \ (k\in M).$$

(Con flujos externos fijos $e_i$, el lado derecho de la conservación es $e_i$.)

**Conservación en C:** de C salen $C\to D$ y $C\to T$; a C llega $A\to C$. Por tanto,

$$f_{CD}+f_{CT}-f_{AC}=0.$$

**c) Dijkstra.** $\pi_i$ es la etiqueta de distancia y $e_i$ el predecesor. $X$ es el conjunto de nodos fijados.

| Paso | Nodo que se fija | $\pi_S$ | $\pi_A$ | $\pi_B$ | $\pi_C$ | $\pi_D$ | $\pi_T$ |
|---|---|---|---|---|---|---|---|
| Inic. | S | **0** | 3 (S) | 6 (S) | ∞ | ∞ | ∞ |
| 1 | A (3) | | **3** | 5 (A) ← 3+2 < 6 | 7 (A) | ∞ | ∞ |
| 2 | B (5) | | | **5** | 7 (A) | 8 (B) | ∞ |
| 3 | C (7) | | | | **7** | 8 (B) (7+1=8, no mejora) | 14 (C) |
| 4 | D (8) | | | | | **8** | 10 (D) ← 8+2 < 14 |
| 5 | T (10) | | | | | | **10** |

Reconstrucción hacia atrás: $T\leftarrow D\leftarrow B\leftarrow A\leftarrow S$.

**Camino óptimo: S → A → B → D → T, coste 10.**

Observación (suma puntos): en el paso 3 hay empate en D ($7+1=8$). Así que **S → A → C → D → T** ($3+4+1+2=10$) también es óptimo. Hay dos caminos de coste mínimo 10.

---

## Pregunta 6 (2,5 puntos) — KKT (Tema 6)

$\max\, -(x-2)^2-(y-1)^2+(1-z)^2$ con las restricciones

- $x^2+y^2+z^2\le 9$
- $x+y+z^2\le 12$
- $x^2-z=2$
- $x\ge0$, $y\ge1$, $z\le3$

**Forma estándar del curso** ($\min$, $g\le0$, $h=0$):

$$\min F=(x-2)^2+(y-1)^2-(1-z)^2$$

| Función | Expresión | Gradiente |
|---|---|---|
| $F$ | | $\nabla F=(2(x-2),\ 2(y-1),\ 2(1-z))$ |
| $g_1$ | $x^2+y^2+z^2-9$ | $(2x,2y,2z)$ |
| $g_2$ | $x+y+z^2-12$ | $(1,1,2z)$ |
| $g_3$ | $-x$ | $(-1,0,0)$ |
| $g_4$ | $1-y$ | $(0,-1,0)$ |
| $g_5$ | $z-3$ | $(0,0,1)$ |
| $h$ | $x^2-z-2$ | $(2x,0,-1)$ |

**a) Factibilidad y valores de la función objetivo.**

| Punto | $g_1$: $x^2+y^2+z^2\le9$ | $g_2$ | $h=0$ | Cotas | Conclusión | $f$ |
|---|---|---|---|---|---|---|
| $x^1=(\sqrt2,3,0)$ | $2+9+0=11>9$ ✗ | $\sqrt2+3\le12$ ✓ | $2-0=2$ ✓ | ✓ | **Infactible** | — |
| $x^2=(2,1,2)$ | $4+1+4=9$ **activa** | $7\le12$ | $4-2=2$ ✓ | $y=1$ **activa** | **Factible, de frontera** ($g_1$ y $y\ge1$ activas) | $0+0+1=\mathbf 1$ |
| $x^3=(1,2,-1)$ | $6<9$ | $4<12$ | $1+1=2$ ✓ | ninguna activa | **Factible**; no satura ninguna desigualdad | $-1-1+4=\mathbf 2$ |

Matiz que conviene escribir: como hay una restricción de **igualdad**, la región factible es una superficie y, en sentido estricto, ningún punto es interior en $\mathbb R^3$. Lo que se pide en la práctica es **qué desigualdades están activas**. En $x^3$ ninguna lo está ("interior" respecto a las desigualdades); en $x^2$ lo están $g_1$ y $g_4$.

**Cota del óptimo.** Es un problema de **maximizar**, así que cualquier punto factible da una **cota inferior**: $f^*\ge \max\{1,2\}=2$.

También se puede acotar por arriba:

- $-(x-2)^2\le0$ y $-(y-1)^2\le0$;
- $z=x^2-2\ge-2$ y $z\le3$, luego $(1-z)^2\le 9$.

Por tanto, $2\le f^*\le 9$.

**b) Puntos KKT.** Condición: $\nabla F+\sum_{i\in I}u_i\nabla g_i+v\nabla h=0$, con $u_i\ge0$ y $v$ libre.

- **$x^1$**: es infactible, así que **no es KKT** (la factibilidad primal forma parte de las condiciones).

- **$x^2=(2,1,2)$**: el conjunto de activas es $I=\{1,4\}$.
  - Gradientes: $\nabla F=(0,0,-2)$, $\nabla g_1=(4,2,4)$, $\nabla g_4=(0,-1,0)$, $\nabla h=(4,0,-1)$.
  - **Independencia lineal**: $\det\begin{pmatrix}4&2&4\\0&-1&0\\4&0&-1\end{pmatrix}=20\neq0$, así que se cumple la condición de regularidad.
  - Sistema:
    - en $x$: $4u_1+4v=0$, luego $v=-u_1$;
    - en $y$: $2u_1-u_4=0$, luego $u_4=2u_1$;
    - en $z$: $-2+4u_1-v=0$, luego $-2+5u_1=0$ y $u_1=2/5$.
  - Resultado: $u_1=2/5\ge0$, $u_4=4/5\ge0$, $v=-2/5$ (libre) y $u_2=u_3=u_5=0$ (inactivas). **$x^2$ es punto KKT.**

- **$x^3=(1,2,-1)$**: no hay desigualdades activas.
  - $\nabla F=(-2,2,4)$ y $\nabla h=(2,0,-1)$.
  - Habría que tener $(-2+2v,\ 2,\ 4-v)=(0,0,0)$, pero la segunda componente vale $2\ne0$. **No es KKT.**

**c) Optimalidad.**

- $x^1$ no es factible, así que no puede ser óptimo.
- $x^3$ cumple la condición de regularidad ($\nabla h\ne0$). Las KKT son **necesarias** para óptimo local, y no se cumplen, así que **$x^3$ no es óptimo local**. Existe una dirección factible de mejora, por ejemplo, bajar $y$ hacia 1.
- $x^2$ es KKT, pero el problema **no es convexo**:
  - la restricción de igualdad $x^2-z=2$ no es afín;
  - el término $+(1-z)^2$ hace que la función a maximizar no sea cóncava.

  Por tanto, las KKT **no garantizan** optimalidad global. De hecho, **$x^2$ NO es óptimo global**, porque $f(x^3)=2>1=f(x^2)$.

  Sí es **óptimo local**. En la superficie $z=x^2-2$, la función queda $\varphi(x,y)=-(x-2)^2-(y-1)^2+(3-x^2)^2$, con $\nabla\varphi(2,1)=(8,0)$. Las direcciones factibles cumplen $20d_1+2d_2\le0$ y $d_2\ge0$, lo que obliga a $d_1\le0$. Entonces $\nabla\varphi^Td=8d_1\le0$: no hay dirección de mejora (máximo local estricto).

  *Para tu información* (no se pedía): el óptimo global está en $y=1$, $x=1-\tfrac{\sqrt2}{2}\approx0{,}293$, $z=x^2-2\approx-1{,}914$, con $f^*=\tfrac{11}{4}+2\sqrt2\approx5{,}58$. Ahí $g_1$ **no** está activa.

**d) Nueva restricción $x^2+y^2+z^2\le 8{,}5$.** El lado derecho baja 0,5, así que la restricción se **endurece**.

- Los multiplicadores actúan como precios sombra: $u_1=2/5$ es lo que empeora la función objetivo por cada unidad que se endurece $g_1$ (en el punto KKT $x^2$).
- Estimación: el valor de $F$ sube unas $u_1\cdot0{,}5=0{,}2$, es decir, $f$ baja de 1 a **≈ 0,8**.

  (Es una estimación lineal, válida para cambios pequeños, y se refiere al óptimo local $x^2$.)
- Respecto al **óptimo global**: allí $g_1$ está inactiva ($u_1=0$, por holguras complementarias), así que endurecerla a 8,5 **no cambia** el valor óptimo global ($\approx5{,}58$, y el punto óptimo sigue siendo factible: $0{,}086+1+3{,}66\approx4{,}75\le8{,}5$).

  En el examen, lo esperado es razonar con el multiplicador ($\approx 0{,}8$). Añadir este matiz demuestra que lo has entendido.
