# Tema 2 — Modelización y resolución práctica

## 1. Qué cae y cómo

- **Resolución gráfica**: en el examen pasado, la pregunta 2 (1,25 puntos). Se usa en T3 (lineal) y en T6 (no lineal con curvas de nivel).
- **Modelizar** un enunciado en palabras (variables, función objetivo, restricciones). Aparece en todos los boletines y puede caer combinado con T3, T4 o T5.
- Teoría corta posible:
  - fases de la modelización;
  - técnicas gráficas, analíticas y numéricas;
  - diferencia entre modelizador y solver;
  - métodos del gradiente y de Newton;
  - condiciones de optimalidad sin restricciones.

## 2. Teoría imprescindible

### Fases de la modelización
1. Descripción del problema real y de los objetivos.
2. Definición de las **variables** (inequívoca, explícita y conceptual: una por cada decisión).
3. Relaciones entre variables y datos.
4. Modelo matemático: restricciones y función objetivo.
5. Resolución, análisis y validación (¿es coherente? ¿es aplicable?).
6. Predicción.

**Elementos de un modelo:**
- *Variables endógenas* (las salidas del modelo) y *exógenas* (los datos, fuera del control del decisor: constantes y parámetros).
- *Restricciones*: desigualdades, igualdades o condiciones lógicas. Las que afectan a una sola variable son **cotas**.
- *Función objetivo*: el criterio. En este curso es única. Conviene simplificarla; por ejemplo, $|x|$ se sustituye por $x^+-x^-$.
- **Escalado**: si se mezclan números de magnitudes muy distintas, aparecen infactibilidades aparentes, soluciones subóptimas y un algoritmo más lento.

### Técnicas de resolución
- **Gráficas**: se dibujan la región factible y las curvas de nivel, y se desplaza la curva en la dirección del gradiente (maximizar) o la contraria (minimizar). Solo sirven hasta 2 o 3 variables, pero dan el óptimo **global**.
- **Analíticas**: se resuelven condiciones de optimalidad (por ejemplo, KKT). Adecuadas para problemas pequeños.
- **Numéricas**: algoritmos iterativos con criterio de mejora y criterio de parada.

### Sin restricciones: $\min_{x\in S}f(x)$
- **Condición necesaria de primer orden**: si $\bar x$ es mínimo local y $f$ es diferenciable, entonces $\nabla f(\bar x)=0$.
- **Condición suficiente de segundo orden**: si $\nabla f(\bar x)=0$ y $H_f(\bar x)$ es **definida positiva** (todos los menores principales dominantes $>0$, o todos los autovalores $>0$), entonces $\bar x$ es mínimo local. Para un máximo, la hessiana tiene que ser definida negativa.
- $\nabla f=0$ **no es suficiente**: $f(x)=x^3$ en $x=0$ es un punto de silla.

### Método del gradiente (versión de las transparencias: maximizar)
1. Se elige $\varepsilon$ y un punto inicial $x'$.
2. Se escribe $f(x'+t\nabla f(x'))$ como función de $t$ y se calcula el $t^*\ge0$ que la maximiza.
3. Se actualiza $x'\leftarrow x'+t^*\nabla f(x')$.
4. **Parada**: si $|\partial f/\partial x_j|\le\varepsilon$ para todo $j$.

Para **minimizar** se usa la dirección $-\nabla f$ y se minimiza en $t$ (es el "máximo descenso" del Tema 7). Solo bajo convexidad o concavidad se garantiza optimalidad. Es simple, pero converge lento y en zigzag.

> **Truco para funciones cuadráticas** $f(x)=\tfrac12x^TQx+q^Tx$: el paso exacto en la dirección $-g$ (con $g=\nabla f$) es $t^*=\dfrac{g^Tg}{g^TQg}$.

### Método de Newton
- **Una variable**: $x_{i+1}=x_i-\dfrac{f'(x_i)}{f''(x_i)}$. Se para cuando $|x_{i+1}-x_i|\le\varepsilon$. Sale de minimizar o maximizar el desarrollo de Taylor de orden 2.
- **Varias variables**: $x'=x-[H_f(x)]^{-1}\nabla f(x)$.
- Converge muy rápido cerca del óptimo, pero necesita la hessiana y que esta sea invertible.

### Modelizador vs. solver
- **Modelizador**: traduce el problema (parámetros, variables, objetivo y restricciones) a un formato que entiende el ordenador. Ejemplos: Pyomo, PuLP (solo lineal), OR-Tools, AIMMS, GAMS.
- **Solver**: aplica el algoritmo para resolverlo. Ejemplos: Gurobi, CPLEX, CBC (entera mixta), GLPK (LP y MIP), IPOPT (no lineal, punto interior).
- **Pyomo**: código abierto, embebido en Python, separa modelo y solver y admite modelos abstractos (modelo separado de los datos).

## 3. Recetas

### Resolución gráfica de un PL (2 variables) — así se puntúa en el examen
1. Cada desigualdad se pasa a recta y se calculan sus **dos cortes con los ejes**.
2. **Semiplano**: se prueba un punto que no esté en la recta, normalmente $(0,0)$.
3. Se sombrea la intersección y se calculan **todos los vértices**, resolviendo los sistemas 2×2 de las rectas que se cortan en la frontera.
4. Se evalúa la función objetivo en cada vértice (tabla). Opcional: dibujar el vector gradiente y una curva de nivel.
5. Conclusión: óptimo único, infinitos óptimos (si dos vértices adyacentes empatan, todo el segmento es óptimo), problema no acotado (región no acotada en la dirección de mejora) o infactible.

> Con región **no acotada**, evaluar los vértices no basta: hay que comprobar que la función no mejora indefinidamente a lo largo de una dirección extrema $d$. Si $cd<0$ al minimizar, el problema es no acotado.

### Resolución gráfica no lineal
- Las curvas de nivel son círculos, elipses, etc. El óptimo es el punto de la región **tangente** a la mejor curva de nivel.
- Ejemplo típico: $\max -(x-3)^2-(y-2)^2$ equivale a buscar el punto de la región **más cercano** a $(3,2)$.

## 4. Ejercicios resueltos

### 4.1 Gráfico lineal (examen pasado, P2)
Está resuelto en el [examen comentado](EXAMEN_curso_pasado_RESUELTO.md#pregunta-2-125-puntos--resolución-gráfica): vértices $(5,0),(15,0),(10,15),(0,20),(0,5)$; $\max 2x-3y=30$ en $(15,0)$.

### 4.2 Gráfico no lineal (Boletín ModRes 12)
$\max -(x-3)^2-(y-2)^2$ s.a. $x^2+y^2\le5$, $x+y\le3$, $x,y\ge0$.

- Equivale a buscar el punto factible más cercano a $(3,2)$, que es infactible: $9+4>5$ y $3+2>3$.
- Proyección de $(3,2)$ sobre la recta $x+y=3$: $(3,2)-\tfrac{(3+2-3)}{2}(1,1)=(2,1)$. Además, $4+1=5\le5$: es factible (está justo en el círculo).
- **$(2,1)$ es el máximo global**, con valor $-2$.
- Es un problema convexo (maximizar una cóncava sobre un convexo), así que todo máximo local es global.
- $(1,2)$ tiene valor $-4<-2$, así que **no es máximo global**. Si fuera máximo local, al ser el problema convexo, sería global. Por tanto, **tampoco es local**.

### 4.3 Método del gradiente (Boletín ModRes 13)
Minimizar $f(x)=x_1+3x_2^2-4x_1x_2+4x_1^2$ desde $x^1=(7,9)$, con 3 iteraciones.

- $\nabla f=(1-4x_2+8x_1,\ 6x_2-4x_1)$.
- Es cuadrática con $Q=\begin{pmatrix}8&-4\\-4&6\end{pmatrix}$ (definida positiva: $8>0$, $48-16=32>0$), así que es estrictamente convexa y el paso exacto es $t^*=g^Tg/g^TQg$.

**Iteración 1**:
- $g=\nabla f(7,9)=(1-36+56,\ 54-28)=(21,26)$.
- $g^Tg=1117$; $Qg=(64,72)$; $g^TQg=3216$.
- $t^*=1117/3216\approx0{,}3473$.
- $x^2=(7,9)-0{,}3473(21,26)\approx(-0{,}2938,\ -0{,}0305)$, con $f\approx0{,}0185$.

(Equivalente "a mano": se escribe $\varphi(t)=f(7-21t,\,9-26t)$ y se resuelve $\varphi'(t)=0$.)

**Iteración 2**:
- $g\approx(-1{,}2289,\ 0{,}9925)$, $t^*\approx0{,}0899$.
- $x^3\approx(-0{,}1833,\ -0{,}1197)$, con $f\approx-0{,}09369$.

**Iteración 3**:
- $g\approx(0{,}0121,\ 0{,}0150)$, $t^*\approx0{,}3473$.
- $x^4\approx(-0{,}18756,\ -0{,}12495)$, con $f\approx-0{,}093750$.

**Óptimo exacto**: $\nabla f=0$ da $(-3/16,\ -1/8)=(-0{,}1875,\ -0{,}125)$, con $f^*=-0{,}09375$. Observa el zigzag: las direcciones consecutivas son perpendiculares.

### 4.4 Newton (Boletín ModRes 14)
$\max 12x^2-3x^4-2x^6$ desde $x_1=1$.

- $f'(x)=24x-12x^3-12x^5=12x(2-x^2-x^4)$ y $f''(x)=24-36x^2-60x^4$.
- En $x_1=1$: $f'(1)=0$, así que $x_2=1$ y el método **para en la primera iteración**, con $\varepsilon=10^{-5}$ o con $10^{-6}$.
- $f''(1)=-72<0$, así que es un máximo local. Como $x^4+x^2-2=0$ da $x=\pm1$, es el máximo global, con $f=7$.
- Moraleja: si el punto inicial ya es estacionario, Newton no se mueve. Prueba también con $x_1=0{,}5$ para ver la convergencia.

## 5. Errores típicos
- En el gráfico: no calcular las intersecciones exactas, dibujar el semiplano equivocado u olvidar $x,y\ge0$.
- Concluir "óptimo único" sin comprobar si la función objetivo es paralela a un lado de la región.
- Gradiente: usar $+\nabla f$ al minimizar, o no optimizar el paso cuando el enunciado lo pide.
- Newton: dividir por $f''=0$, o no comprobar el signo de $f''$ para distinguir máximo de mínimo.

## 6. Autoevaluación

<details><summary>1. ¿Por qué la técnica gráfica da óptimos globales?</summary>
Porque se ve toda la región factible y se desplaza la curva de nivel hasta el último punto que toca la región.
</details>

<details><summary>2. Condiciones suficientes de mínimo local sin restricciones.</summary>
$\nabla f(\bar x)=0$ y $H_f(\bar x)$ definida positiva.
</details>

<details><summary>3. Escribe la iteración de Newton en $\mathbb R^n$.</summary>
$x'=x-H_f(x)^{-1}\nabla f(x)$.
</details>

<details><summary>4. ¿Qué diferencia hay entre Pyomo e IPOPT?</summary>
Pyomo es un modelizador; IPOPT es un solver de optimización no lineal.
</details>

<details><summary>5. ¿Puede $x+4y$ valer 40 en la región de ModRes 2?</summary>
Hay que calcular el máximo y el mínimo en los vértices. Si $40$ está entre ambos, sí, porque la región es convexa y la función continua (teorema de valores intermedios).
</details>

## 7. Práctica recomendada (Boletín ModRes)
- ⭐ 2, 3, 5, 9, 17 (gráficos lineales, del estilo de la pregunta 2 del examen).
- ⭐ 11, 12, 15 (gráficos no lineales; enlazan con T6).
- ⭐ 13 (gradiente) y 14 (Newton, empezando también desde otro punto).
- 18, 19, 20, 21 (solo modelizar).
