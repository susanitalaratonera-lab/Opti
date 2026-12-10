# Tema 5 — Problemas de optimización en redes ⭐⭐

## 1. Qué cae y cómo

En el examen pasado, la pregunta 4a (0,5) y la pregunta 5 (1,5), unos **2 puntos**:

- definir **unimodular / totalmente unimodular** y explicar su importancia en el PFCM;
- dibujar la **red con flujos** de un problema (parámetros $(l,u,c)$ y eliminación de flujos externos);
- escribir la **formulación general del PFCM** y la **conservación de flujo** en un nodo concreto;
- aplicar **Dijkstra** paso a paso, con el camino y el coste.

También pueden caer: formular un problema de **transporte**, de **asignación** o de **flujo máximo** como PFCM (boletín), el dual del camino más corto o definiciones de grafos.

## 2. Teoría imprescindible

### Grafos
- **Grafo** $G=(N,M)$: nodos y arcos. **Dirigido**: los arcos son pares ordenados $(i,j)$. **No dirigido**: $\{i,j\}$. Sin lazos.
- **Completo**: $n(n-1)$ arcos (dirigido) o $n(n-1)/2$ (no dirigido).
- **Subgrafo**: $N'\subseteq N$, $M'\subseteq M$. **Subgrafo de expansión**: además, $N'=N$.
- Nodos adyacentes, incidencia y **grado** de un nodo (número de aristas incidentes).
- **Cadena**: secuencia de aristas enlazadas. **Cadena cerrada**: $v_0=v_r$. **Camino**: cadena sin vértices repetidos. **Circuito o ciclo**: cadena cerrada que solo repite el primer y el último nodo.
- **Conexo**: hay una cadena (no dirigida) entre cualquier par de nodos. **Fuertemente conexo**: hay una cadena dirigida.
- **Árbol**: conexo y sin ciclos. **Árbol de expansión**: árbol que es subgrafo de expansión.
- **Proposición 4.1** (equivalencias de árbol, con $n$ nodos): conexo y sin ciclos ⇔ conexo con $n-1$ aristas ⇔ sin ciclos con $n-1$ aristas ⇔ sin ciclos, y añadir una arista crea exactamente un ciclo ⇔ conexo, y quitar cualquier arista lo desconecta ⇔ cada par de nodos está unido por un único camino.
- **Hamiltoniano**: circuito que pasa por todos los vértices. Su versión de optimización es el viajante (TSP), que es NP-duro.
- **Euleriano**: cadena cerrada que usa todas las aristas una vez. Existe ⇔ todos los nodos tienen grado par (Königsberg, 1736). Su versión de optimización es el cartero chino (fácil; la versión mixta es NP-completa).
- **Matriz de adyacencia** $\bar A_{n\times n}$: $\bar a_{ij}=1$ si $(i,j)\in M$.
- **Matriz de incidencia** $\bar B_{n\times m}$ (nodo-arco): $+1$ en el nodo inicial del arco, $-1$ en el final y 0 en el resto. Cada columna tiene un $+1$ y un $-1$.

### Redes con flujo
- **Arco** $k$: $(l_k,u_k,c_k)$ = cota inferior, capacidad y coste por unidad (si es negativo, es un beneficio).
- **Flujo externo** en el nodo $i$: $[l^e_i,u^e_i,c^e_i]$. Positivo significa que el flujo entra en la red; negativo, que sale. Es fijo si $l^e_i=u^e_i$.
- **Eliminar flujos externos**: se crea un nodo nuevo, con un arco nuevo→$i$ si el flujo externo de $i$ es positivo, o un arco $i$→nuevo si es negativo. Los parámetros de esos arcos se toman del flujo externo. En el camino más corto se usa el "**arco de vuelta**" $n\to1$ con $(1,1,0)$.

### PFCM (problema de flujo en redes a coste mínimo)
$MO_i$ son los arcos que **salen** de $i$ y $MT_i$ los que **llegan** a $i$.

$$\begin{aligned}\min\ &\sum_{k\in M}c_kf_k\\ \text{s.a. }&\sum_{k\in MO_i}f_k-\sum_{k\in MT_i}f_k=0 &&i\in N\quad\text{(conservación: sale = entra)}\\ &l_k\le f_k\le u_k&&k\in M.\end{aligned}$$

- Forma matricial: $\min c^Tf$ s.a. $\bar Bf=0$, $l\le f\le u$.
- Con flujos externos fijos $e_i$: la conservación queda $\sum_{MO_i}f_k-\sum_{MT_i}f_k=e_i$.

### Unimodularidad (pregunta de examen)
- $A\in\mathbb Z^{p\times p}$ es **unimodular** si $\det A=\pm1$.
- $A\in\mathbb Z^{p\times q}$ es **totalmente unimodular (TU)** si toda submatriz cuadrada es singular o unimodular (todo menor vale $0$ o $\pm1$).
- **Proposición 4.4 / Corolario 4.1**: si $A$ es TU y $b$ es entero, todas las SBF de $Ax=b$, $x\ge0$ son enteras. Por tanto, si hay óptimo, hay uno entero.
- **Proposición 4.5**: la matriz de incidencia de un grafo dirigido es TU.
- **Proposición 4.6**: en un PFCM con capacidades (y flujos externos) enteros, toda SBF es entera.
- **Por qué importa**: estos problemas, aunque se quieran enteros, **se resuelven como PL** (símplex, eficiente) sin ramificación y acotación. La integralidad sale gratis. Se puede sustituir $f\in\{0,1\}$ por $0\le f\le1$.

### Casos particulares del PFCM

| Problema | Formulación | Observaciones |
|---|---|---|
| **Flujo máximo** de 1 a $n$ | $\max F$ s.a. conservación con $+F$ en la fuente, $-F$ en el sumidero y 0 en el resto; $0\le f\le u$ | Como PFCM: arco de vuelta $n\to1$ con $(0,\infty,-1)$ y coste 0 en el resto |
| **Transporte** (grafo bipartito $N_1$ oferta, $N_2$ demanda) | $\min\sum c_kf_k$ s.a. $\sum_{MO_i}f_k\le s_i$ ($i\in N_1$), $\sum_{MT_j}f_k=d_j$ ($j\in N_2$), $f\ge0$ | Es factible solo si $\sum s_i\ge\sum d_j$ |
| **Asignación** ($\lvert N_1\rvert=\lvert N_2\rvert$, $s=d=1$) | $\sum_{MO_i}f_k=1$, $\sum_{MT_j}f_k=1$, $f_k\in\{0,1\}$ | Por TU, $0\le f\le1$ basta. Si los tamaños no cuadran, se añaden nodos ficticios con coste 0 (el "suplente") |
| **Camino más corto** de 1 a $n$ | PFCM con $e_1=1$, $e_n=-1$ y $f_k\in\{0,1\}$ | Con costes $\ge0$ basta $f\ge0$. Con ciclos negativos es NP-completo |

### Dual del camino más corto
- Primal: $\min c^Tf$ s.a. $-\bar Bf=-e$, $f\ge0$.
- **Dual**: $\max\ \pi_n-\pi_1$ s.a. $\pi_j-\pi_i\le c_{ij}$ para todo arco $(i,j)$, normalizando $\pi_1=0$.
- Interpretación: $\pi_i$ es el precio del billete de autobús de 1 a $i$. Nadie debe preferir "bus hasta $i$ y luego taxi de $i$ a $j$" ($\pi_j\le\pi_i+c_{ij}$).
- Las etiquetas $\pi_i$ de Dijkstra son exactamente estas variables duales.

### Algoritmo de Dijkstra (con etiquetado; **costes $\ge0$**)
1. $X=\emptyset$, $\pi_i=\infty$, $e_i=-1$. Si un arco no existe, su coste es $\infty$.
2. Se añade el origen: $X=\{1\}$, $\pi_1=0$, $e_1=0$. Para el resto, $\pi_i=c_{1i}$ y $e_i=1$.
3. Repetir:
   - (i) elegir $i\notin X$ con el **menor** $\pi_i$;
   - (ii) añadirlo a $X$;
   - (iii) para cada $j\notin X$: si $\pi_j>\pi_i+c_{ij}$, hacer $\pi_j=\pi_i+c_{ij}$ y $e_j=i$;
   - (iv) terminar cuando $X=N$.
4. El camino se reconstruye **hacia atrás** con los predecesores $e$.

## 3. Recetas

**Formular un problema como PFCM** (lo que piden los boletines):
1. Nodos: orígenes, intermedios y destinos (más un nodo ficticio si hace falta).
2. Arcos, cada uno con $(l,u,c)$.
3. Flujos externos $[\cdot]$ en orígenes y destinos, y después eliminarlos (nodo nuevo o arco de vuelta).
4. Escribir la conservación en cada nodo y las cotas.

**Dijkstra en el examen**: haz una **tabla** con una fila por iteración (nodo fijado, etiquetas y predecesores), marca en negrita las etiquetas definitivas y **señala los empates**: pueden existir caminos óptimos alternativos.

## 4. Ejercicios resueltos (verificados)

### 4.1 Examen pasado, P5 (red, PFCM, conservación en C, Dijkstra)
[Ver la solución completa](EXAMEN_curso_pasado_RESUELTO.md#pregunta-5-15-puntos--redes-tema-5). Resultado: S → A → B → D → T, de coste 10. Hay un empate: S → A → C → D → T también cuesta 10.

### 4.2 Ejemplo de Dijkstra de las transparencias
Las etiquetas finales son $\pi=(0,2,2,3,3)$. El nodo 5 se va actualizando: primero 6 (vía 2), después 5 (vía 3) y finalmente 3 (vía 4). Rehazlo como práctica.

### 4.3 Transporte (Boletín PFCM 2)
- Almacenes: $A_1(4)$, $A_2(2)$, $A_3(3)$. Ventas: $V_1,V_2,V_3$, con 3 cada una.
- Arcos existentes y costes: $A_1V_1$ 3, $A_1V_2$ 1, $A_2V_1$ 4, $A_2V_2$ 2, $A_3V_2$ 3, $A_3V_3$ 3.

$$\min 3f_{11}+f_{12}+4f_{21}+2f_{22}+3f_{32}+3f_{33}$$

s.a.
- $f_{11}+f_{12}\le4$, $f_{21}+f_{22}\le2$, $f_{32}+f_{33}\le3$;
- $f_{11}+f_{21}=3$, $f_{12}+f_{22}+f_{32}=3$, $f_{33}=3$;
- $f\ge0$.

Como red: nodo fuente con arcos $(0,s_i,0)$ a cada almacén, arcos almacén→venta $(0,\infty,c)$, arcos venta→sumidero $(3,3,0)$ y un arco de vuelta.

**Óptimo: coste 23**, con $f_{11}=1$, $f_{12}=3$, $f_{21}=2$, $f_{33}=3$.

### 4.4 Asignación (Boletín PFCM 5)
Tres proyectos y cuatro contratistas (cada uno, como mucho un proyecto; "–" significa que no se puede).

- $x_{pc}\in\{0,1\}$, con $\sum_cx_{pc}=1$ para cada proyecto y $\sum_px_{pc}\le1$ para cada contratista. Equivalente: añadir un proyecto ficticio con coste 0.
- **Óptimo: P1→B (16), P2→A (16), P3→D (22), total 54 mil €.**

### 4.5 Suministro de agua (Boletín PFCM 3)
Transporte con $D_1(45)$, $D_2(65)$ y demandas $A=30$, $B=40$, $C=30$.

**Óptimo 575**: $D_1\to B$ 15, $D_1\to C$ 30, $D_2\to A$ 30, $D_2\to B$ 25.

## 5. Errores típicos
- Conservación de flujo con el signo cambiado o dejándose arcos. **Sale − entra = 0** (o $=e_i$).
- Aplicar Dijkstra con costes negativos: no es válido.
- En Dijkstra, actualizar nodos que ya están en $X$, o no actualizar el predecesor.
- No justificar la unimodularidad diciendo **qué matriz** es TU (la de incidencia) y **qué se consigue** (SBF enteras, así que basta la PL).
- En transporte, poner "$=$" en la oferta cuando la oferta total supera la demanda: debe ser "$\le$".

## 6. Autoevaluación

<details><summary>1. Define matriz totalmente unimodular.</summary>
Una matriz entera en la que toda submatriz cuadrada tiene determinante 0, 1 o −1.
</details>

<details><summary>2. ¿Por qué la asignación no necesita variables binarias explícitas?</summary>
La matriz de restricciones es TU y $b$ es entero, así que las SBF son 0/1 y basta con $0\le f\le1$.
</details>

<details><summary>3. ¿Cómo se convierte el flujo máximo en un PFCM?</summary>
Se añade un arco de vuelta del sumidero a la fuente con coste −1 y capacidad ∞, y coste 0 en el resto. Minimizar equivale entonces a maximizar el flujo que vuelve.
</details>

<details><summary>4. Escribe el dual del camino más corto e interprétalo.</summary>
$\max\pi_n-\pi_1$ s.a. $\pi_j-\pi_i\le c_{ij}$. Son los precios de un bus que no puede ser más caro que combinarlo con un taxi.
</details>

<details><summary>5. Enuncia tres caracterizaciones equivalentes de un árbol.</summary>
Por ejemplo: conexo y sin ciclos; conexo con $n-1$ aristas; cada par de nodos unido por un único camino.
</details>

<details><summary>6. ¿Cuándo existe una cadena de Euler?</summary>
Cuando el grafo es conexo y todos los nodos tienen grado par.
</details>

## 7. Práctica recomendada (Boletín PFCM)
- ⭐⭐ Dijkstra: inventa redes de 6 o 7 nodos y resuélvelas en tabla (el boletín no trae ninguna).
- ⭐ 2, 3, 5 (formular como red: transporte y asignación).
- ⭐ 4 (asignación con capacidades por turno: alumnos → turnos, capacidades 2, 2, 3, 3; resultado 12).
- 6 (veleros: red multiperiodo con inventario), 7 (nivelación de terreno).
