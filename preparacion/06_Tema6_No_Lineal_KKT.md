# Tema 6 — Optimización no lineal con restricciones (KKT) ⭐⭐⭐

## 1. Qué cae y cómo

En el examen pasado, la pregunta 6 (2,5 puntos), con este esquema fijo, que es el mismo que el del boletín:

1. **Factibilidad** de unos puntos: ¿interior o frontera? (qué restricciones están activas), valor de la función objetivo y **una cota** del óptimo.
2. ¿Son **puntos KKT**? Si lo son, **calcular los multiplicadores**.
3. ¿Son **óptimos locales o globales**? (convexidad, comparar valores).
4. **Sensibilidad**: si cambia el lado derecho de una restricción, estimar el nuevo óptimo con los multiplicadores.

Teoría corta posible: enunciar el teorema KKT, la dualidad lagrangiana débil o fuerte, el duality gap, o explicar el método de penalización exterior o el del lagrangiano aumentado.

## 2. Teoría imprescindible

### 2.1 Por qué hace falta algo más que $\nabla f=0$
En un punto de la frontera no se puede uno mover en cualquier dirección, así que $\nabla f(\bar x)$ no tiene por qué anularse. Se estudian las **direcciones**:
- **Direcciones de descenso**: $D_D(f,x)=\{d: f(x+\lambda d)<f(x)\ \forall\lambda\in(0,\delta)\}$.
- **Direcciones factibles**: $D_F(S,x)=\{d: x+\lambda d\in S\ \forall\lambda\in(0,\delta)\}$.
- **Proposición 6.1**: si $\nabla f(x)^Td<0$, entonces $d$ es de descenso. Si $f$ es convexa, también al revés.
- Se definen $D^D_-=\{d:\nabla f^Td<0\}$ y se cumple $D^D_-\subseteq D_D\subseteq D^D_+$.
- **Teorema 6.1**: con $f$ y $S$ convexos, $\bar x$ es óptimo (local y global) ⇔ $D_D\cap D_F=\emptyset$.
- **Teorema 6.2**: si $\bar x$ es mínimo local, entonces $D^D_-\cap D_F=\emptyset$ (condición necesaria).
- Con desigualdades, $I(x)=\{i: g_i(x)=0\}$ son las **restricciones activas**, y $D^F_-=\{d:\nabla g_i(x)^Td<0\ \forall i\in I\}$.
- **Teorema 6.3**: si $\bar x$ es mínimo local, entonces $D^D_-\cap D^F_-=\emptyset$. Esta es la "esencia" de las KKT: $-\nabla f$ tiene que quedar dentro del cono generado por los $\nabla g_i$ activos.

### 2.2 Teorema KKT (Teorema 6.5) — para memorizar palabra por palabra
Problema: $\min f(x)$ s.a. $g_i(x)\le0$ ($i=1..m$), $h_j(x)=0$ ($j=1..l$).

**Hipótesis**:
- $\bar x$ es factible;
- $f$ y las $g_i$ activas son diferenciables en $\bar x$, y las $g_i$ inactivas son continuas;
- las $h_j$ son continuamente diferenciables;
- **los gradientes $\nabla g_i(\bar x)$ ($i\in I$) y $\nabla h_j(\bar x)$ son linealmente independientes** (*cualificación de restricciones*, LICQ).

**Tesis**: si $\bar x$ es mínimo local, existen escalares **únicos** $u_i$ y $v_j$ tales que

$$\boxed{\ \nabla f(\bar x)+\sum_{i=1}^mu_i\nabla g_i(\bar x)+\sum_{j=1}^lv_j\nabla h_j(\bar x)=0,\qquad u_ig_i(\bar x)=0,\qquad u_i\ge0,\qquad v_j\ \text{libres}\ }$$

Nombres de las condiciones:
- **Factibilidad primal (FP)**: $g(\bar x)\le0$, $h(\bar x)=0$.
- **Factibilidad dual (FD)**: la ecuación del gradiente y $u\ge0$.
- **Holguras complementarias (HC)**: $u_ig_i=0$. Una restricción inactiva tiene $u_i=0$.

Un punto con multiplicadores que cumplen todo esto es un **punto KKT**. Los $u$ y $v$ son los **multiplicadores de Lagrange**.

**Lo que dice y lo que no dice el teorema:**
- KKT es una condición **necesaria** de mínimo local (bajo LICQ), **no suficiente**: también la cumplen máximos y puntos de silla.
- **Bajo convexidad** ($f$ convexa, $g_i$ convexas, $h_j$ **afines**), todo punto KKT es **mínimo global**: es una condición suficiente.
- Si un punto factible cumple LICQ y **no** es KKT, **no es mínimo local**.

### 2.3 Interpretación de los multiplicadores (sensibilidad)
- $-\nabla f(\bar x)=\sum_{i\in I}u_i\nabla g_i(\bar x)$: cada multiplicador mide **cuánto mejora la función objetivo por cada unidad que se relaja la restricción**. Son precios sombra, como en PL.
- Para $\min f$ con $g_i(x)\le b_i$: $\ \dfrac{\partial f^*}{\partial b_i}\approx-u_i$. Al **relajar** ($b_i\uparrow$), $f^*$ baja $\approx u_i\Delta b_i$; al **endurecer**, sube.
- Para una igualdad $h(x)=b$: $\partial f^*/\partial b\approx-v$ (su signo puede ser cualquiera).
- Es una aproximación **lineal y local**: buena para cambios pequeños y peor cuanto mayor es el cambio. En el Ejemplo 6.2, con $u_2=2u_1$, resulta que relajar $b_1$ en 1 unidad mejora más que relajar $b_2$ en 1.

### 2.4 Dualidad lagrangiana
- Primal: $\min f(x)$ s.a. $g\le0$, $h=0$, $x\in S$ ($S$ agrupa las restricciones "fáciles", que no se dualizan).
- **Dual**: $\max_{u\ge0,\,v}\ L_D(u,v)=\inf_{x\in S}\{f(x)+u^Tg(x)+v^Th(x)\}$. Tiene tantas variables como restricciones dualizadas.
- Aplicado a un PL estándar, se recupera el dual de PL.
- **Dualidad débil (Teorema 6.6)**: $f(x)\ge L_D(u,v)$ para todo par factible. Se demuestra con la definición de ínfimo y con $u\ge0$, $g\le0$, $h=0$.
  - Corolarios: si los valores coinciden, ambos son óptimos; si el primal es no acotado, $L_D\equiv-\infty$; si el dual es no acotado, el primal es infactible.
- **Duality gap**: $\inf(\text{P})-\sup(\text{D})>0$. Puede existir en problemas no convexos.
- **Dualidad fuerte (Teorema 6.7)**: si el problema es **convexo** y cumple la **condición de Slater** (existe $\hat x$ con $g(\hat x)<0$, $h(\hat x)=0$, y $0\in\mathrm{int}\,h(S)$), no hay gap. Además, el dual alcanza su óptimo y se cumplen las HC.
- **Teorema 6.8**: si $\bar x$ y $(\bar u,\bar v)$ son óptimos sin gap, entonces $\bar x$ es KKT con multiplicadores $(\bar u,\bar v)$. Es decir, **multiplicadores = variables duales**.

### 2.5 Algoritmos
- **Penalización exterior**: se resuelve $\min_xf(x)+\rho_tP(x)$ con $\rho_t\to\infty$ ($\rho_{t+1}=\gamma\rho_t$, $\gamma>1$). La función $P$ cumple $P\ge0$, $P=0$ ⇔ $x$ factible, y es continua.
  - **Absoluta**: $P^a=\sum\max\{0,g_i\}+\sum|h_j|$. Es exacta para $\rho>\bar\rho$ (Teorema 6.10, $\bar\rho$ mayor que $\max|$multiplicador$|$), pero no es diferenciable.
  - **Cuadrática**: $P^c=\sum\max\{0,g_i\}^2+\sum h_j^2$. Es diferenciable, pero necesita $\rho\to\infty$: el óptimo no se alcanza para ningún $\rho$ finito y la hessiana queda **mal condicionada**. Ejemplo 6.3: $x_1^t=2\rho/(1+2\rho)\to1$.
  - **Teorema 6.9**: los puntos límite son óptimos globales si el problema es factible; si es infactible, minimizan la infactibilidad.
- **Lagrangiano aumentado**:
  $$L^A_\rho(x,v)=f(x)+\sum_jv_jh_j(x)+\frac\rho2\sum_jh_j(x)^2.$$
  - Si $v=\bar v$, el óptimo $\bar x$ se alcanza con $\rho$ **finito** (Teorema 6.11). Se mantiene la diferenciabilidad.
  - Actualización de multiplicadores: $v^{t+1}=v^t+\rho^th(x^{t+1})$ y $u^{t+1}=\max\{0,u^t+\rho^tg(x^{t+1})\}$.
  - $\rho$ solo se aumenta si no mejoran la factibilidad y las HC.
  - Criterio de parada: factibilidad dual, HC y factibilidad primal por debajo de $\varepsilon$.

## 3. Receta KKT para el examen (en este orden)

1. **Pasar a la forma estándar**: $\min$ (si es $\max f$, se usa $F=-f$), $g_i(x)\le0$ (las "$\ge$" pasan restando: $a\ge b\Rightarrow b-a\le0$) y $h_j=0$. **Incluye las cotas de las variables** ($x\ge0$ se escribe $-x\le0$).
2. Tabla de **gradientes** de $F$, de cada $g_i$ y de cada $h_j$.
3. Para cada punto:
   - (a) **Factibilidad**: sustituir en todas las restricciones. Si es infactible, se termina: **no es KKT**.
   - (b) **Activas** $I(\bar x)$. Frontera si $I\ne\emptyset$; "interior" respecto a las desigualdades si $I=\emptyset$. Con igualdades no hay interior en sentido estricto: coméntalo.
   - (c) **LICQ**: los gradientes activos y los de las igualdades son linealmente independientes (rango o determinante).
   - (d) **Sistema** $\nabla F+\sum_{i\in I}u_i\nabla g_i+\sum_jv_j\nabla h_j=0$ con las **inactivas a 0**.
   - (e) **Signos**: todos los $u_i\ge0$ significa que es KKT. Si algún $u_i<0$ o el sistema es incompatible, **no es KKT**.
4. **Optimalidad**:
   - Si el problema es **convexo** (comprobar las hessianas de $F$ y de cada $g_i$, y que las $h$ sean afines), KKT ⇒ **óptimo global**.
   - Si no es convexo, KKT solo da un candidato. **Compara valores** entre los puntos factibles: si otro es mejor, el candidato no es global. Para decidir si es local, estudia las direcciones factibles o la condición de segundo orden.
   - Si no es KKT pero cumple LICQ, **no es óptimo local**.
5. **Cotas**: al maximizar, todo punto factible da una **cota inferior** del óptimo; al minimizar, una **cota superior**. Para la cota contraria, usa las restricciones (región acotada) o la dualidad débil.
6. **Sensibilidad**: $\Delta f^*\approx u_i\cdot(\text{cantidad que se relaja})$. Al **endurecer**, empeora lo mismo. Di siempre que es una **estimación local**.

## 4. Ejercicios resueltos (verificados)

### 4.1 Examen pasado, P6
[Ver la solución completa](EXAMEN_curso_pasado_RESUELTO.md#pregunta-6-25-puntos--kkt-tema-6). En resumen:
- $x^2=(2,1,2)$ es KKT con $u_1=2/5$, $u_4=4/5$, $v=-2/5$.
- $x^3$ es factible pero no es KKT; $x^1$ es infactible.
- El problema no es convexo y $f(x^3)>f(x^2)$, así que $x^2$ no es global (sí local).
- Endurecer $g_1$ en 0,5 da $f\approx1-0{,}2=0{,}8$.

### 4.2 Boletín T6, problema 5 (convexo, con sensibilidad)
$\max x+3y$ s.a. $x^2+5y^2\le105$, $x\ge0$, $y\ge4$. Punto $(5,4)$.

- **Forma estándar**: $\min F=-x-3y$, con $g_1=x^2+5y^2-105$, $g_2=-x$ y $g_3=4-y$.
- **Factibilidad**: $25+80=105$ (activa), $x=5>0$ (inactiva), $y=4$ (activa). Factible y de frontera, con $I=\{1,3\}$.
- **Gradientes**: $\nabla F=(-1,-3)$, $\nabla g_1=(2x,10y)=(10,40)$, $\nabla g_3=(0,-1)$. Son linealmente independientes.
- **Sistema**: $(-1,-3)+u_1(10,40)+u_3(0,-1)=0$.
  - Primera componente: $u_1=1/10$.
  - Segunda: $-3+4-u_3=0$, así que $u_3=1$.
  - Ambos son $\ge0$: **es KKT**.
- **Global**: $F$ es lineal (convexa) y las $g$ son convexas ($x^2+5y^2$ tiene hessiana $\mathrm{diag}(2,10)$, definida positiva), así que el problema es convexo y $(5,4)$ es el **óptimo global**, con beneficio $17$.
- **Sensibilidad**:
  - Si la capacidad pasa a $x^2+5y^2\le107$ (relaja 2): el beneficio sube $\approx u_1\cdot2=0{,}2$, hasta $\approx17{,}2$.
  - Una unidad más del segundo artículo ($y\ge5$) endurece $g_3$ en 1: el beneficio baja $\approx u_3\cdot1=1$. **Pero ojo**: con $y\ge5$ se necesita $x^2\le105-125<0$, así que el problema se vuelve **infactible** ($y\le\sqrt{21}\approx4{,}58$). La estimación solo vale para cambios pequeños. Es un comentario que da puntos.

### 4.3 Boletín T6, problema 4 (con igualdad)
$\min x^2+y^2+xy$ s.a. $x+y=50$, $x\ge0$, $y\le10$. Punto $(40,10)$.

- **Forma estándar**: $h=x+y-50$, $g_1=-x$, $g_2=y-10$.
- **Factibilidad**: $h=0$ ✓; $x=40>0$ (inactiva); $y=10$ (activa).
- **Gradientes**: $\nabla f=(2x+y,\ 2y+x)=(90,60)$, $\nabla h=(1,1)$, $\nabla g_2=(0,1)$. Son linealmente independientes.
- **Sistema**: $(90,60)+v(1,1)+u_2(0,1)=0$.
  - Primera componente: $v=-90$.
  - Segunda: $60-90+u_2=0$, así que $u_2=30\ge0$. **Es KKT.**
- **Convexidad**: la hessiana $\begin{pmatrix}2&1\\1&2\end{pmatrix}$ es definida positiva y las restricciones son afines, así que es el **mínimo global**, con $f=2100$.
- **Interpretación**:
  - $u_2=30$: si la cota pasa a $y\le11$, el coste baja $\approx30$ (exacto: $2071$, baja 29).
  - $v=-90$: si la suma exigida pasa a 51, el coste sube $\approx90$ (exacto: $2191$, sube 91).

### 4.4 Boletín T6, problema 6 (convexo, y un caso sin KKT)
$\min -12x+3y$ s.a. $y-x^2\ge1$.

- La región $y\ge x^2+1$ es el epigrafo de una convexa, así que es convexa. Con objetivo lineal, **el problema es convexo**.
- **Óptimo**: sobre la frontera, $\varphi(x)=-12x+3(x^2+1)$, y $\varphi'(x)=-12+6x=0$ da $x=2$, $y=5$, $F=-9$.
- **KKT**: $g=1+x^2-y$, $\nabla g=(2x,-1)=(4,-1)$. El sistema $(-12,3)+u(4,-1)=0$ da $u=3\ge0$ ✓. Es el óptimo global.
- **Nueva restricción $y-x^2\ge0{,}8$** (relaja $0{,}2$): $F^*\approx-9-3\cdot0{,}2=-9{,}6$ (aquí es exacto).
- **Con $\max x+y$**: no está acotado ($y\to\infty$). Tampoco puede haber punto KKT: $(-1,-1)+u(2x,-1)=0$ obliga a $u=-1<0$.

## 5. Errores típicos
- **No pasar a la forma estándar** antes de escribir las KKT. Es el error número uno con "$\max$" y con restricciones "$\ge$".
- Olvidar las **cotas de las variables** ($y\ge1$, $z\le3$) como restricciones, que pueden estar activas.
- Meter las restricciones **inactivas** en el sistema con $u\ne0$ (las HC obligan a $u=0$).
- Decir "es KKT, luego es óptimo global" **sin convexidad**.
- Exigir signo a $v$ (el multiplicador de una igualdad es **libre**).
- No comprobar LICQ. Si falla, el teorema no aplica y un óptimo podría no ser KKT.
- En sensibilidad, confundir relajar con endurecer, o no decir que es una estimación.

## 6. Autoevaluación

<details><summary>1. Enuncia el teorema de KKT completo (con hipótesis).</summary>
Ver la sección 2.2: factibilidad, diferenciabilidad, LICQ ⇒ existen $u\ge0$ y $v$ con $\nabla f+\sum u\nabla g+\sum v\nabla h=0$ y $u_ig_i=0$.
</details>

<details><summary>2. ¿Es KKT una condición necesaria, suficiente o ambas?</summary>
Necesaria para mínimo local (bajo LICQ). Suficiente para mínimo global si el problema es convexo.
</details>

<details><summary>3. ¿Qué significa $u_i=0$ en una restricción activa?</summary>
Que relajarla no mejora el objetivo en primera aproximación: la restricción "no molesta" aunque esté saturada (caso degenerado).
</details>

<details><summary>4. ¿Qué es el duality gap y cuándo es 0?</summary>
Es la diferencia entre el óptimo primal y el dual. Vale 0 en problemas convexos con la condición de Slater.
</details>

<details><summary>5. ¿Por qué la penalización cuadrática necesita $\rho\to\infty$ y el lagrangiano aumentado no?</summary>
En el óptimo, el gradiente de la penalizada es $\nabla f(\bar x)\ne0$. El término $v^Th$ del lagrangiano aumentado compensa ese gradiente cuando $v=\bar v$.
</details>

<details><summary>6. Para $\max f$, ¿cómo escribes las KKT sin pasar a min?</summary>
$\nabla f=\sum u_i\nabla g_i+\sum v_j\nabla h_j$, con $u\ge0$ y $g\le0$. Es lo mismo cambiando el signo de $f$. Usa una sola convención.
</details>

## 7. Práctica recomendada (Boletín T6) — haz todos los apartados "a mano" y salta los de Pyomo
- ⭐⭐ **5, 4, 6**: KKT, multiplicadores, globalidad y sensibilidad.
- ⭐ 3: puntos $(500,500,0)$ y $(80,0,25)$. Escribe las KKT y compruébalos.
- ⭐ 1 y 2: acotar la región, interior/frontera, cotas del óptimo (como el apartado a del examen).
- ⭐ 7: problema de **maximizar una función convexa**, que no es un problema convexo. Fíjate en por qué no se puede asegurar la globalidad.
- Transparencias: Ejemplos 6.1 y 6.2 (puntos $(2,1)$ y $(0,0)$).
