# Tema 7 — Optimización y aprendizaje automático

## 1. Qué cae y cómo

En el examen pasado, la pregunta 4b (0,5 puntos): **reformulación lineal de la regresión por desviaciones absolutas ($L_1$)**.

Lo más probable este año, en preguntas cortas:
- **linealizar** un valor absoluto, un min-max o un max-min (el boletín de linealización es justo eso);
- el método del gradiente o el gradiente estocástico (idea, paso, ventajas e inconvenientes);
- **SVM**: el problema primal, la deducción del dual, qué son los vectores soporte y el margen suave o los kernels.

## 2. Teoría imprescindible

### 2.1 Regresión en norma $L_p$
Residuo: $r_i=y_i-\sum_p\beta_px_{ip}$.

| Norma | Problema | Tipo |
|---|---|---|
| $L_2$ (mínimos cuadrados, Gauss) | $\min\sum_i r_i^2$ | Convexo; tiene solución explícita $\beta=(X^TX)^{-1}X^Ty$ |
| $L_1$ (desviaciones absolutas, Boscovich) | $\min\sum_i\lvert r_i\rvert$ | **Linealizable** |
| $L_\infty$ (mínima desviación máxima, Cauchy) | $\min\max_i\lvert r_i\rvert$ | **Linealizable** |

**$L_1$ lineal**: $\min\sum_i(r_i^++r_i^-)$ s.a. $r_i^+-r_i^-=y_i-\sum_p\beta_px_{ip}$, $r^\pm\ge0$, $\beta$ libre.

**$L_\infty$ lineal**: $\min z$ s.a. $z\ge y_i-\sum_p\beta_px_{ip}$ y $z\ge-(y_i-\sum_p\beta_px_{ip})$ para todo $i$.

### 2.2 Reformulaciones lineales (tabla para memorizar)

| Elemento no lineal | Reformulación | Condición |
|---|---|---|
| $\lvert f(x)\rvert\le b$ (restricción) | $f(x)\le b$ y $-f(x)\le b$ | Siempre (es convexa) |
| $\lvert f(x)\rvert\ge b$ (restricción) | $f(x)\ge b-My$ y $-f(x)\ge b-M(1-y)$, con $y\in\{0,1\}$ | **No linealizable sin binarias** (región no convexa) |
| $\min\sum c_j\lvert x_j\rvert$ | $x_j=x_j^+-x_j^-$, $\lvert x_j\rvert=x_j^++x_j^-$, $x^\pm\ge0$ | **Requiere $c_j>0$**: en el óptimo, una de las dos partes vale 0 |
| $\min\max_i f_i(x)$ | $\min z$ s.a. $z\ge f_i(x)$ para todo $i$ | Al minimizar |
| $\max\min_i f_i(x)$ | $\max z$ s.a. $z\le f_i(x)$ para todo $i$ | Al maximizar |
| $\min\max_if_i+\max_jg_j$ | $\min z_1+z_2$ con $z_1\ge f_i$ y $z_2\ge g_j$ | $s+t$ restricciones (en lugar de $s\cdot t$) |
| $\lvert f\rvert$ en la función objetivo | $\lvert f\rvert=\max\{f,-f\}$, así que queda un min-max | Al minimizar |

Ojo: $-\lvert x\rvert$ es cóncava. **Minimizar** $-\lvert x\rvert$ (o maximizar $\lvert x\rvert$) **no** se linealiza así.

### 2.3 Método del gradiente / máximo descenso (Cauchy, 1847)
- La dirección de máximo descenso es $d=-\nabla f(x)$. Iteración: $x^{t+1}=x^t-\lambda_t\nabla f(x^t)$. Se para cuando $\lVert\nabla f\rVert<\varepsilon$.
- **El tamaño del paso es clave**:
  - si es pequeño, la convergencia es muy lenta;
  - si es grande, el método diverge u oscila (ejemplo $f=x^2$ desde 10, con $\lambda=0{,}005$, $0{,}2$ y $0{,}8$);
  - con *line search*, $\min_{\lambda\ge0}f(x^t+\lambda d^t)$, aunque en la práctica no compensa calcularlo exacto.
- **Ventajas**: flexible, escalable y fácil de implementar.
- **Inconvenientes**:
  - zigzag;
  - convergencia como mucho lineal, que depende del condicionamiento de la hessiana;
  - sensible al paso;
  - se puede atascar en óptimos locales.

  Mejoras: "desviar" el gradiente, con $-A\nabla f$ (información de segundo orden) o $-\nabla f+v$.
- **En ML**: se minimiza el error regularizado $E(w,b)=\frac1n\sum L(y_i,f(x_i))+\alpha R(w)$. Para la regresión lineal con pérdida $\frac12(y-f)^2$:
  - $w_j\leftarrow w_j-\lambda\frac1n\sum(f(x_i)-y_i)x_{ij}$;
  - $b\leftarrow b-\lambda\frac1n\sum(f(x_i)-y_i)$.
- **Gradiente estocástico (SGD)**: en cada iteración se usa una submuestra $S^t$, con $w^{t+1}=w^t-\lambda_t\frac{1}{\lvert S^t\rvert}\sum_{i\in S^t}\nabla Q_i(w^t)$.
  - Ventajas: menos cálculo por iteración, representativo si $n$ es grande, y reduce el riesgo de quedarse en óptimos locales tempranos.
  - Inconveniente: los outliers de una muestra pueden desviarlo.
  - Variantes: *momentum* ($d^t=\nabla Q+\eta d^{t-1}$), SGD promediado, AdaGrad, RMSProp.

### 2.4 SVM (máquinas de vectores soporte), con datos separables
- Hiperplano $w^Tx+b=0$. Regla: se clasifica según el signo de $w^Tx_0+b$.
- **Normalización**: $\min_i\lvert w^Tx^i+b\rvert=1$. Entonces las restricciones son $y_i(w^Tx^i+b)\ge1$.
- La distancia del punto más cercano al hiperplano es $1/\lVert w\rVert$. **Maximizar el margen** equivale a minimizar $\lVert w\rVert^2$.
- **Primal**:
  $$\min_{w,b}\tfrac12w^Tw\quad\text{s.a.}\quad y_i(w^Tx^i+b)-1\ge0\ \ \forall i.$$
  Es **convexo** (objetivo cuadrático estrictamente convexo, restricciones lineales), así que el óptimo global es **único**.
- **Deducción del dual**. Lagrangiana: $L=\frac12w^Tw-\sum u_i[y_i(w^Tx^i+b)-1]$. Al imponer $\nabla_{w,b}L=0$:
  - (1) $\sum_iu_iy_i=0$ (el peso total de las observaciones $+$ y $-$ es el mismo);
  - (2) $w=\sum_iu_iy_ix^i$ (el vector normal es combinación lineal de las observaciones).

  Sustituyendo:
  $$\max_u\ \sum_iu_i-\tfrac12\sum_i\sum_ju_iu_jy_iy_j(x^i)^Tx^j\quad\text{s.a.}\quad\sum_iu_iy_i=0,\ \ u\ge0.$$
  Es una maximización cóncava. Por dualidad fuerte (problema convexo), resolver el primal o el dual da lo mismo.
- **Vectores soporte**: las observaciones con $u_i>0$. Por HC, son las que **saturan** su restricción: las más cercanas al hiperplano. El hiperplano solo depende de ellas.
- **Recuperar el primal**: $w=\sum\bar u_iy_ix^i$, y $b$ se despeja de una restricción con $\bar u_i>0$, que está saturada.
- **Clasificar**: signo de $\sum_iu_iy_i(x^i)^Tx_0+b$, donde $(x^i)^Tx_0$ funciona como medida de "semejanza".
- **¿Primal o dual?**: el primal tiene $l$ restricciones y $n$ variables; el dual, 1 restricción y $l$ variables, pero escribirlo cuesta $O(l^2n)$.
- **Datos no separables**:
  - ampliar el espacio de características (por ejemplo, $(x_1,x_2)\to(x_1,x_2,x_1x_2)$) o usar **kernels** $k(x^i,x^j)$ en lugar de $(x^i)^Tx^j$. Riesgo: sobreajuste;
  - **margen suave**: $\min\frac12w^Tw+\frac Ml\sum s_i$ s.a. $y_i(w^Tx^i+b)-1\ge-s_i$, $s\ge0$. En el dual aparece la cota $0\le u_i\le M/l$. Elegir $M$ es clave.

### 2.5 Programación dinámica (solo la introducción)
- Se resuelve un problema complejo a base de subproblemas por **etapas**, sin resolver nunca dos veces el mismo subproblema.
- Ingredientes: etapas, **estados** en cada etapa, **acciones** en cada estado y **transiciones** al siguiente estado (deterministas o probabilísticas, como en reinforcement learning).

## 3. Ejercicios resueltos — Boletín de linealización (completo)

**P1.**
- $\min\max\{x,y\}$ s.a. $x+y\le10$, $x,y\ge0$ se convierte en $\min z$ s.a. $z\ge x$, $z\ge y$, $x+y\le10$, $x,y\ge0$.
- $\max\min\{3x+y,2y\}$ s.a. $x+2y\ge8$, $y\le5$ se convierte en $\max z$ s.a. $z\le3x+y$, $z\le2y$, $x+2y\ge8$, $y\le5$. (Óptimo $z=10$, con $y=5$ y $x\ge5/3$.)

**P2.**
- $\min\lvert x-3\rvert+\lvert y+2\rvert$ s.a. $x+y=1$, $x\ge0$ se convierte en $\min a^++a^-+b^++b^-$ s.a. $x-3=a^+-a^-$, $y+2=b^+-b^-$, $x+y=1$, $x\ge0$, $a^\pm,b^\pm\ge0$ ($y$ libre).
- $\min\lvert x-y\rvert$ con $0\le x,y\le10$ se convierte en $\min t$ s.a. $t\ge x-y$, $t\ge y-x$, $0\le x,y\le10$.

**P3.**
- $\lvert x-y\rvert\le3$ se convierte en $x-y\le3$ y $-x+y\le3$ (es lineal).
- $\lvert2x-3y\rvert\ge5$ es una **disyunción no convexa**, así que no es un PL puro. Opciones:
  - con binaria: $2x-3y\ge5-My$ y $-2x+3y\ge5-M(1-y)$, con $y\in\{0,1\}$;
  - o resolver los dos PL ($2x-3y\ge5$ y $3y-2x\ge5$) y quedarse con el mejor. En $\min x$: la rama 1 da $x=2{,}5$; la rama 2 da $x=0$ (con $y\ge5/3$). **Óptimo $x=0$.**

**P4.**
- $\min\lvert x-y\rvert+\max\{x,2y\}$ s.a. $x\le10$, $x,y\ge0$ se convierte en $\min t_1+t_2$ s.a. $t_1\ge x-y$, $t_1\ge y-x$, $t_2\ge x$, $t_2\ge2y$, $x\le10$, $x,y\ge0$.
- $\min\max_{i}\{c_ix+d_i\}$, $x\ge0$, se convierte en $\min z$ s.a. $z\ge c_ix+d_i$ ($i=1,2,3$), $x\ge0$.
- $\max\min_{j}\{a_jx+b_j\}$, $0\le x\le10$, se convierte en $\max z$ s.a. $z\le a_jx+b_j$ ($j=1,2$), $0\le x\le10$.

**Ejemplo MSR (transparencias)**: "la diferencia entre los anuncios de TV más radio y los de internet más prensa no supera 5":

$$\lvert x_1+x_2-x_3-x_4\rvert\le5\ \Longleftrightarrow\ x_1+x_2-x_3-x_4\le5\ \text{ y }\ -x_1-x_2+x_3+x_4\le5.$$

## 4. Errores típicos
- Linealizar $\lvert f\rvert\ge b$ con dos restricciones a la vez: eso exige **las dos**, cuando la condición es que se cumpla **una u otra**.
- Usar $x^+-x^-$ con coeficientes negativos en la función objetivo: no garantiza que $x^+x^-=0$.
- En la reformulación $L_1$: olvidar que $\beta$ es **libre** o poner una sola variable por residuo.
- En SVM: confundir vectores soporte (con $u_i>0$, sobre el margen) con observaciones cualesquiera.

## 5. Autoevaluación

<details><summary>1. Reformula la regresión $L_\infty$ como un PL.</summary>
$\min z$ s.a. $-z\le y_i-\sum_p\beta_px_{ip}\le z$ para todo $i$.
</details>

<details><summary>2. ¿Por qué $\min\sum c_j|x_j|$ necesita $c_j>0$ para la reformulación $x^+-x^-$?</summary>
Para que en el óptimo convenga anular una de las dos partes y así $x^++x^-=|x|$. Con $c_j<0$ convendría hacer las dos partes enormes.
</details>

<details><summary>3. ¿Qué dos condiciones se obtienen al derivar la lagrangiana de la SVM?</summary>
$\sum u_iy_i=0$ y $w=\sum u_iy_ix^i$.
</details>

<details><summary>4. ¿Qué son los vectores soporte?</summary>
Las observaciones con multiplicador $u_i>0$. Por holguras complementarias saturan $y_i(w^Tx^i+b)=1$: son las más cercanas al hiperplano.
</details>

<details><summary>5. Ventajas e inconvenientes del SGD frente al gradiente clásico.</summary>
Ventajas: iteraciones más baratas y menos riesgo de quedarse en óptimos locales tempranos. Inconveniente: es ruidoso y sensible a outliers en la muestra.
</details>

## 6. Práctica recomendada
- ⭐⭐ Boletín de linealización completo: hazlo sin mirar la sección 3.
- ⭐ Deducir el dual de la SVM a mano.
- Laboratorio del método del gradiente: ver el efecto del paso en $f(x)=x^2$.
