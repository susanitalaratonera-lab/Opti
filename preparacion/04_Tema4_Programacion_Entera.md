# Tema 4 — Programación entera

## 1. Qué cae y cómo

- **No salió en el examen pasado**, pero tiene boletín propio (PLyEntera). Es candidato claro a aparecer como:
  - **ramificación y acotación (B&B)** a mano, resolviendo gráficamente los subproblemas (Boletín PLyEntera 1);
  - **modelizar con variables binarias** (costes fijos, "al menos k de m", implicaciones lógicas, localización…);
  - teoría corta: por qué redondear no sirve, por qué la entera es difícil, o qué son las cotas LB y UB.
- Enlaza con T5 (la unimodularidad hace que algunos problemas enteros se resuelvan como lineales) y con T7 (las disyunciones necesitan binarias).

## 2. Teoría imprescindible

- **PLE**: $\min cx$ s.a. $Ax=b$, $x\ge0$, $x\in\mathbb Z^n$. Si solo algunas variables son enteras, es **entera mixta**.
- La PL está en la **clase P**; la PLE es **NP-completa/NP-dura**. La dificultad viene de la **pérdida de convexidad** de la región factible.
- **Redondear la solución relajada no sirve**. Ejemplo de clase: $\min -5x_1-8x_2$ s.a. $x_1+x_2\le6$, $5x_1+9x_2\le45$.
  - La relajación da $(2{,}25,\ 3{,}75)$ con $z=-41{,}25$.
  - Redondeando: $(2,4)$ es infactible y $(2,3)$ da $-34$.
  - El óptimo entero es $(0,5)$, con $z=-40$: está lejos de la solución relajada.
- **Relajación lineal** (quitar la integralidad). Al **minimizar**:
  - el óptimo de la relajación es una **cota inferior (LB)** del óptimo entero;
  - cualquier punto entero factible da una **cota superior (UB)**;
  - en cada momento, $(UB-LB)/LB$ es la desviación máxima posible respecto al óptimo (el *gap*).

### Modelado con binarias (tabla para memorizar)

| Situación | Formulación |
|---|---|
| Proyecto $j$ solo si se hace $k$ | $x_j\le x_k$ |
| Como mucho uno de $\{1,2,3\}$ | $x_1+x_2+x_3\le1$ |
| **Producción acotada**: 0 o entre $l_j$ y $u_j$ | $l_jy_j\le x_j\le u_jy_j$, con $y_j\in\{0,1\}$ |
| **Coste fijo** $f_j$ si $x_j>0$ | objetivo $f_jy_j+c_jx_j$; restricción $x_j\le My_j$ |
| $x$ toma valores en $\{v_1,\dots,v_l\}$ | $x=\sum v_iy_i$, con $\sum y_i=1$ e $y_i\in\{0,1\}$ |
| **Al menos una** de dos restricciones | $\sum a_{1j}x_j\le b_1+My$ y $\sum a_{2j}x_j\le b_2+M(1-y)$ |
| **Al menos $k$ de $m$** | $\sum_j a_{ij}x_j\le b_i+My_i$ para cada $i$, con $\sum_i y_i=m-k$ |
| **Si $f(x)>0$ entonces $g(x)\ge0$** | $f(x)\le M(1-y)$ y $-g(x)\le My$ |

### Problemas clásicos
- **Gestión de capital**: $\max cx$ s.a. $Ax\le b$, $x\in\{0,1\}^n$.
- **Mochila**: una sola restricción, $\sum p_jx_j\le P$. Es la que se usa para probar algoritmos.
- **Suma de subconjuntos**: caso particular de la mochila (NP-duro).
- **Localización** (versión simple):
  $$\min\sum_{i,j}c_{ij}x_{ij}+\sum_if_iy_i\quad\text{s.a.}\quad\sum_ix_{ij}=d_j,\ \ \sum_jx_{ij}\le\Big(\sum_jd_j\Big)y_i,\ \ x\ge0,\ \ y\in\{0,1\}.$$

### Ramificación y acotación (minimizar, región acotada) — algoritmo del curso
- **Inicialización**: $LB=-\infty$, $UB=+\infty$. La lista es $L=\{1\}$ (la relajación $L_1$), con potencial $LB_1=-\infty$, y $x_{best}=\emptyset$.
- **Paso 1**:
  - Se elige de $L$ el subproblema con **mejor potencial** (el menor $LB_j$); si hay empate, el de **índice más bajo**. Se saca de $L$ y se resuelve su relajación.
  - Si es infactible, se pasa al Paso 2.
  - Si $\bar x$ es entera y $\bar z<UB$: se actualiza $UB=\bar z$ y $x_{best}=\bar x$, y se **podan** todos los subproblemas de $L$ con $LB_k\ge UB$.
  - Si $\bar x$ no es entera y $\bar z<UB$: se **ramifica** en la variable **más alejada de ser entera** (parte fraccionaria más próxima a 0,5; si hay empate, la de menor índice). Se crean dos hijos, uno con $x_i\le\lfloor\bar x_i\rfloor$ y otro con $x_i\ge\lceil\bar x_i\rceil$, ambos con potencial $\bar z$.
  - Si $\bar z\ge UB$: se **poda por cota**.
- **Paso 2**: $LB=\min_{k\in L}LB_k$. Si $L=\emptyset$ o $LB=UB$, se termina: $x_{best}$ es el óptimo (si $x_{best}=\emptyset$, no hay solución entera). Si no, se vuelve al Paso 1.

Consideraciones:
- Tiene convergencia finita en problemas acotados, pero es exponencial en el peor caso.
- Se puede paralelizar.
- En problemas mixtos, solo se ramifica en las variables enteras.
- Las alternativas son los **planos de corte** y los algoritmos híbridos (branch & cut).

## 3. Recetas

**Modelizar con binarias**: (1) se define con palabras qué significa $y=1$; (2) se traduce cada frase lógica con la tabla de arriba; (3) se comprueban los casos $y=0$ e $y=1$.

**B&B en el examen**: para cada nodo, dibuja el árbol con: el número de nodo, la restricción añadida, $\bar x$, $\bar z$, su potencial y si se ramifica, se poda o se actualiza $UB$. Si piden "resolver gráficamente", dibuja la región de cada subproblema, que es la región anterior recortada por la nueva cota.

## 4. Ejercicios resueltos (verificados)

### 4.1 Boletín PLyEntera 1 — B&B
$\min -x_1-x_2$ s.a. $-2x_1+5x_2\le10$, $2x_1+x_2\le8$, $x\ge0$, $x\in\mathbb Z^2$.

**$L_1$ (relajación)**: el óptimo está en la intersección de las dos rectas.
- De la segunda, $x_2=8-2x_1$. Sustituyendo, $-2x_1+40-10x_1=10$, así que $x_1=2{,}5$ y $x_2=3$.
- $\bar x=(2{,}5,\ 3)$ y $\bar z=-5{,}5$. No es entera.
- Solo $x_1$ es fraccionaria, así que se ramifica en ella: $L_2$ con $x_1\le2$ y $L_3$ con $x_1\ge3$, ambos con potencial $-5{,}5$.

**$L_2$** ($x_1\le2$): menor índice ante el empate de potenciales.
- Con $x_1=2$ en $-2x_1+5x_2\le10$: $x_2\le2{,}8$.
- $\bar x=(2,\ 2{,}8)$ y $\bar z=-4{,}8$.
- Se ramifica en $x_2$: $L_4$ con $x_2\le2$ y $L_5$ con $x_2\ge3$, ambos con potencial $-4{,}8$.

**$L_3$** ($x_1\ge3$): ahora es el de mejor potencial ($-5{,}5$).
- Con $x_1=3$ en $2x_1+x_2\le8$: $x_2\le2$.
- $\bar x=(3,2)$ y $\bar z=-5$. **Es entera**: $UB=-5$ y $x_{best}=(3,2)$.
- **Poda**: $L_4$ y $L_5$ tienen potencial $-4{,}8\ge-5=UB$, así que se eliminan.

$L=\emptyset$, fin. **Óptimo entero $(3,2)$, con $z=-5$** (es decir, $\max x_1+x_2=5$).

```
            L1: (2.5, 3), z=-5.5
           x1<=2 /        \ x1>=3
   L2: (2, 2.8), z=-4.8    L3: (3, 2), z=-5  -> UB=-5 (entera)
   x2<=2 /   \ x2>=3
     L4       L5     -> podados (potencial -4.8 >= UB=-5)
```

### 4.2 "La fiesta" (transparencias)
Variables binarias $J,P,M,L,G$ (1 si la persona asiste).

$$\max 120J+500P+200M+100L+250G$$

- "Juan no asistirá a menos que asista Luis": $J\le L$.
- "Juan tampoco asistirá si Pedro y María asisten los dos": $J+P+M\le2$.
- "Pedro no se lleva bien con Gloria": $P+G\le1$.
- "Pedro no asistirá a menos que María y Luis asistan juntos": $P\le M$ y $P\le L$.

**Óptimo: invitar a Pedro, María y Luis, con beneficio 800.**

### 4.3 Oficina de correos (Boletín PLyEntera 3)
- Variable: $x_i$ = número de trabajadores que **empiezan** el día $i$ ($i=1$ lunes, …, $7$ domingo), con $x_i\in\mathbb Z_{\ge0}$.
- El día $j$ trabajan los que empezaron $j,\ j-1,\dots,j-4$ (índices cíclicos). Por ejemplo, el lunes: $x_1+x_7+x_6+x_5+x_4\ge17$.
- Objetivo: $\min\sum_i x_i$.

Resultado: **23 trabajadores**. (b) Con 4 días de trabajo y 3 de descanso (ventana de 4): **27 trabajadores**.

### 4.4 Estaciones de bomberos (Boletín PLyEntera 9) — cubrimiento de conjuntos
- $y_j=1$ si se construye en $U_j$.
- Para cada ubicación $i$: $\sum_{j:\,t_{ij}\le15}y_j\ge1$. Por ejemplo, para $U_1$: $y_1+y_2\ge1$; para $U_5$: $y_4+y_5+y_6\ge1$.
- Objetivo: $\min\sum_jy_j$.

**Óptimo: 2 estaciones**, por ejemplo en $U_2$ y $U_4$.

### 4.5 El informático (transparencias)
- $x_{ij}=1$ si al encargo $i$ le dedica $j$ días ($i=1..8$, $j=1..10$).
- $\max\sum_{i,j}c_{ij}x_{ij}$ s.a. $\sum_jx_{ij}=1$ para cada $i$ (al menos un día y como mucho 10), $\sum_{i,j}j\,x_{ij}\le30$, $x\in\{0,1\}$.
- Es la técnica de "variable con un número finito de valores": permite que el pago no sea lineal en los días.

## 5. Errores típicos
- Redondear la solución de la relajación y darla como óptima.
- En B&B: elegir mal el siguiente nodo (el curso usa **mejor potencial** y, si hay empate, menor índice), olvidar podar al actualizar $UB$, o poner potenciales mal (el hijo hereda el $\bar z$ del padre).
- Confundir las cotas: al **minimizar**, la relajación da la cota **inferior**; al **maximizar**, la **superior**.
- En las M grandes de modelado: elegir una $M$ que no sea lo bastante grande (tiene que ser una cota válida).

## 6. Autoevaluación

<details><summary>1. ¿Por qué la programación entera es más difícil que la lineal?</summary>
Porque se pierde la convexidad de la región factible: ya no basta con ir de vértice en vértice. Es NP-dura.
</details>

<details><summary>2. Modela: "si se abre la planta A, la producción $x$ debe estar entre 100 y 500".</summary>
$100y\le x\le500y$, con $y\in\{0,1\}$.
</details>

<details><summary>3. Modela: "se debe cumplir al menos 2 de estas 3 restricciones $g_i(x)\le b_i$".</summary>
$g_i(x)\le b_i+My_i$ para $i=1,2,3$, con $y_1+y_2+y_3=1$ e $y_i$ binarias.
</details>

<details><summary>4. En B&B de minimizar, el nodo actual tiene $\bar z=-38$ y $UB=-40$. ¿Qué haces?</summary>
Podar por cota: $-38\ge-40$, así que nada de esa rama puede mejorar la mejor solución conocida.
</details>

<details><summary>5. ¿Cuándo se puede resolver un problema entero como uno lineal?</summary>
Cuando la matriz es totalmente unimodular y $b$ es entero (por ejemplo, un PFCM con datos enteros; ver T5).
</details>

## 7. Práctica recomendada (Boletín PLyEntera)
- ⭐⭐ 1 (B&B con los subproblemas dibujados).
- ⭐ 2 (autobuses: gráfico con variables enteras), 3, 9 (modelizar).
- 4, 5, 6, 7, 8 (modelizar y resolver).
