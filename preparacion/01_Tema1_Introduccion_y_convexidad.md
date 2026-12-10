# Tema 1 — Introducción a la optimización matemática

## 1. Qué cae y cómo

- No tuvo pregunta propia en el examen pasado, pero **es la base** de:
  - el Tema 3: puntos extremos, soluciones básicas, Carathéodory;
  - el Tema 6: convexidad ⇒ KKT suficientes; local = global.
- Posibles preguntas de teoría corta:
  - definir conjunto convexo, poliedro, politopo, punto extremo o función convexa;
  - **demostrar que en programación convexa todo óptimo local es global**;
  - clasificar un problema (lineal, entero, convexo, no lineal);
  - tipos de algoritmos (exacto, aproximado, heurístico).

## 2. Teoría imprescindible

### Problema de optimización
Es un par $(F,c)$: $F$ es el conjunto factible y $c$ la función de coste. Se busca $x\in F$ con $c(x)\le c(y)$ para todo $y\in F$ (**óptimo global**).

- **Óptimo local**: existe $\varepsilon>0$ tal que $c(\bar x)\le c(y)$ para todo $y\in F\cap B(\bar x,\varepsilon)$.
- "Programación" significa *planificación*, no código (Dantzig, 1947).

### Tipos de combinaciones (tabla clave)

| Combinación | Condición sobre los $\lambda_i$ | Conjunto generado | Ejemplo |
|---|---|---|---|
| Lineal | ninguna | subespacio vectorial | $\mathbb R^n$ |
| Afín | $\sum\lambda_i=1$ | subespacio afín | hiperplano |
| Cónica | $\lambda_i\ge0$ | cono convexo | cuadrante, octante |
| Convexa | $\sum\lambda_i=1$, $\lambda_i\ge0$ | conjunto convexo | politopo |

### Definiciones
- **Conjunto convexo**: toda combinación convexa de puntos de $S$ está en $S$. Gráficamente, el segmento que une dos puntos cualesquiera queda dentro. **La intersección de convexos es convexa.**
- **Envoltura convexa** $\mathrm{conv}(S)$: el conjunto de todas las combinaciones convexas de puntos de $S$.
- **Hiperplano**: $H(v,r)=\{x: v^Tx=r\}$, donde $v$ es el vector normal. **Semiespacio**: $\{x: v^Tx\le r\}$.
- **Poliedro**: intersección **finita** de semiespacios, $\{x: Ax\le b\}$.
- **Politopo**: envoltura convexa de un número finito de puntos. **Poliedro acotado ⇔ politopo.**
- **Rayo**: $\{x+\lambda d:\lambda\ge0\}$. **Cono convexo**: contiene todas las combinaciones cónicas de sus puntos.
- **Punto extremo** de un convexo $S$: no se puede escribir como combinación convexa *estricta* de dos puntos distintos de $S$. Es decir, si $z=\lambda x+(1-\lambda)y$ con $\lambda\in(0,1)$, entonces $z=x=y$.
- **Dirección** de $S$: $d\neq0$ tal que el rayo $\{x+\lambda d\}$ está en $S$ para todo $x\in S$. **Dirección extrema**: no es combinación cónica estricta de dos direcciones distintas.
- **Función convexa** (sobre un dominio convexo $S$):
  $f(\lambda x+(1-\lambda)y)\le\lambda f(x)+(1-\lambda)f(y)$ para todo $\lambda\in(0,1)$.
  - Estrictamente convexa: desigualdad estricta si $x\ne y$.
  - Cóncava: $-f$ es convexa.
  - Convexa y cóncava a la vez ⇔ afín.
  - Gráficamente, la cuerda queda por encima de la gráfica.
- **Epigrafo**: $\mathrm{epi}(f)=\{(x,y): y\ge f(x)\}$. $f$ es convexa ⇔ su epigrafo es convexo.
- El dominio importa: $x^3$ no es convexa en $\mathbb R$, pero sí en $[0,\infty)$.

### Resultados sobre poliedros $S=\{x:Ax\le b,\ x\ge0\}$
- **Caracterización de punto extremo**: $\bar x$ es punto extremo ⇔ en $\bar x$ se **saturan $n$ restricciones linealmente independientes**. Si se saturan más, el punto es *degenerado*.
- Si $S\neq\emptyset$: (i) tiene al menos un punto extremo; (ii) tiene un número finito de ellos; (iii) **tiene direcciones extremas ⇔ no es acotado**; (iv) tiene un número finito de direcciones extremas.
- **Teorema de Carathéodory (representación)**: $\bar x\in S$ ⇔ $\bar x=\sum_i\lambda_ix^i+\sum_j\mu_jd^j$, con $\sum\lambda_i=1$, $\lambda_i\ge0$ y $\mu_j\ge0$. Es decir, **combinación convexa de los puntos extremos más combinación cónica de las direcciones extremas**. La representación no tiene por qué ser única.

### Clases de problemas (de más general a más particular)

| Clase | Definición | Ventajas | Inconvenientes |
|---|---|---|---|
| **No lineal** | $\min c(x)$, $g_i(x)\le0$, $h_j(x)=0$ | Gran generalidad | Difícil; óptimos locales ≠ globales |
| **Convexa** | $c$ y $g_i$ convexas, $h_j$ **afines** | Local ⇒ global; combinación convexa de óptimos es óptimo | No se pueden usar técnicas enumerativas |
| **Lineal** | todo afín | Además, $F$ es un poliedro, hay un nº finito de candidatos (vértices) y algoritmos eficientes (polinomiales) | Menos general |
| **Entera** | además, $x\in\mathbb Z^n$ | Se pueden usar técnicas enumerativas | $F$ no es convexo; NP-duro |

Los problemas combinatorios (camino más corto, flujo máximo…) son casos particulares de la programación lineal entera.

### Los tres lemas de programación convexa (con demostración, para memorizar)

**Lema 1. El conjunto factible de un problema convexo es convexo.**
Sean $x,y\in F$ y $z=\lambda x+(1-\lambda)y$.
- Para cada $h_j$ (afín): $h_j(z)=\lambda h_j(x)+(1-\lambda)h_j(y)=0$.
- Para cada $g_i$ (convexa): $g_i(z)\le\lambda g_i(x)+(1-\lambda)g_i(y)\le0$.

Por tanto, $z\in F$. ∎

**Lema 2. En un problema convexo, todo óptimo local es global.**
Supongamos que $x$ es óptimo local pero no global. Entonces existe $y\in F$ con $c(y)<c(x)$. Por el Lema 1, $\lambda x+(1-\lambda)y\in F$, y por convexidad de $c$:

$$c(\lambda x+(1-\lambda)y)\le\lambda c(x)+(1-\lambda)c(y)<c(x)\quad\text{para todo }\lambda\in[0,1).$$

Haciendo $\lambda\to1$ obtenemos puntos factibles tan cerca de $x$ como queramos y con coste menor. Esto contradice que $x$ sea óptimo local. ∎

**Lema 3. La combinación convexa de dos óptimos globales es un óptimo global.**
$z$ es factible por el Lema 1, y $c(z)\le\lambda c(x)+(1-\lambda)c(y)=c(x)$. Como $x$ es óptimo, $c(z)=c(x)$. ∎

### Algoritmos
Un **algoritmo** es un procedimiento paso a paso, con instrucciones inequívocas, que parte de unas condiciones iniciales y termina devolviendo el resultado o una aproximación.

- **Exactos**: siempre devuelven un óptimo. Los hay de *optimalidad global* y de *optimalidad local*.
- **Aproximados ($\lambda$-aproximados)**: garantizan $OPT\le c(x)\le\lambda\,OPT$ (minimizar, $\lambda>1$) o $\lambda\,OPT\le c(x)\le OPT$ (maximizar, $\lambda<1$).
- **Heurísticos**: no garantizan nada, pero son muy rápidos (genéticos, colonias de hormigas…). Se usan en problemas NP-duros.

Proceso de resolución de un problema real: problema real → análisis → modelo y algoritmo → implementación → verificación → validación y sensibilidad.

## 3. Recetas

**¿Es convexo este conjunto?**
1. Si está definido por $g_i(x)\le0$ con todas las $g_i$ convexas y por igualdades afines, es convexo (Lema 1).
2. Intersección de convexos ⇒ convexo.
3. Para probar que **no** lo es, basta encontrar dos puntos del conjunto cuyo punto medio no esté en él.

**¿Es convexa esta función?** (dos veces diferenciable)
- La hessiana es semidefinida positiva en todo el dominio. En la práctica, con los **menores principales**:
  - todos los menores principales dominantes $>0$ ⇒ definida positiva ⇒ estrictamente convexa;
  - para semidefinida, todos los menores principales (no solo los dominantes) $\ge0$.
- La suma de convexas es convexa. Una norma es convexa. Una función afín es convexa y cóncava.

**¿Es un punto extremo?** Se cuentan las restricciones saturadas linealmente independientes, y tiene que haber $n$.

## 4. Ejercicio resuelto

**Clasifica y razona** el problema $\min x^2+y^2+xy$ s.a. $x+y=50$, $x\ge0$, $y\le10$ (boletín T6, problema 4).
- La hessiana es $\begin{pmatrix}2&1\\1&2\end{pmatrix}$, con menores $2>0$ y $4-1=3>0$: es definida positiva, así que la función objetivo es estrictamente convexa.
- Las restricciones son afines.
- **Es un problema de programación convexa** (no lineal): todo óptimo local es global y, al ser estrictamente convexo, el óptimo es único.

**¿Es convexa la región $\{(x,y): y-x^2\ge1\}$?** Se reescribe como $g(x,y)=1+x^2-y\le0$. $g$ es convexa (suma de una convexa y una afín), así que **sí** (es el epigrafo de $x^2+1$).

**¿Es convexa $\{(x,y,z): x^2-z=2\}$?** No: es una igualdad **no afín**. Por ejemplo, $(1,0,-1)$ y $(-1,0,-1)$ están en el conjunto, pero su punto medio $(0,0,-1)$ cumple $0+1=1\neq2$.

## 5. Errores típicos
- Decir que un problema con una igualdad no lineal es convexo. Las igualdades tienen que ser **afines**.
- Confundir poliedro con politopo: un poliedro puede ser no acotado.
- Olvidar que la función convexa tiene que estar definida sobre un **dominio convexo**.
- En los lemas, no justificar que $z$ es factible antes de usar la convexidad de $c$.

## 6. Autoevaluación

<details><summary>1. ¿Qué diferencia hay entre una combinación cónica y una convexa?</summary>
En las dos, $\lambda_i\ge0$; en la convexa, además, $\sum\lambda_i=1$.
</details>

<details><summary>2. Enuncia la caracterización de los puntos extremos de $\{Ax\le b, x\ge0\}$.</summary>
$\bar x$ es punto extremo ⇔ en él se saturan $n$ restricciones linealmente independientes.
</details>

<details><summary>3. ¿Cuándo tiene direcciones extremas un poliedro no vacío?</summary>
Si y solo si es no acotado.
</details>

<details><summary>4. Demuestra que en programación convexa local ⇒ global.</summary>
Ver el Lema 2.
</details>

<details><summary>5. ¿Por qué un problema entero no es convexo aunque las funciones sean lineales?</summary>
Porque $F\subset\mathbb Z^n$ es un conjunto discreto: el punto medio de dos puntos enteros no tiene por qué ser entero.
</details>

<details><summary>6. ¿Qué es un algoritmo 2-aproximado para un problema de minimizar?</summary>
Uno que devuelve $x$ con $OPT\le c(x)\le 2\,OPT$.
</details>

## 7. Práctica recomendada
- Boletín ModRes 16(b): describir la envoltura convexa de 4 puntos con desigualdades. ⭐
- Repasar la clasificación del problema en cada ejercicio de los boletines de T3, T4 y T6 antes de resolverlo.
