# TEMA 5 — Optimización en redes: PFCM, unimodularidad y Dijkstra

Mismo formato que los apuntes del Tema 3. En el examen pasado fueron unos **2 puntos**: la 4a (unimodularidad, 0,5) y la 5 (red con flujos, PFCM, conservación en un nodo y Dijkstra, 1,5).

## 0. Qué es y para qué sirve

Muchos problemas (transporte, asignación, camino más corto, flujo máximo) se pueden dibujar como una **red**: nodos unidos por arcos por los que "circula" algo (mercancía, agua, personas…). Todos son casos particulares de un mismo problema: el **PFCM** (problema de flujo en redes a coste mínimo).

Lo mejor: aunque se quieran soluciones **enteras**, se resuelven como **PL normales** gracias a la **unimodularidad**. No hace falta B&B.

---

## Paso 0: vocabulario de grafos (preguntas cortas)

- **Grafo** G = (N, M): nodos y arcos. **Dirigido**: arcos (i, j) con sentido. No dirigido: aristas {i, j}.
- **Cadena**: secuencia de aristas enlazadas. **Camino**: cadena sin repetir vértices. **Ciclo**: cadena cerrada que solo repite el primero y el último.
- **Conexo**: hay cadena entre cualquier par de nodos. **Árbol**: conexo y sin ciclos. Con n nodos, equivale a: conexo con n − 1 aristas ⇔ sin ciclos con n − 1 aristas ⇔ un único camino entre cada par.
- **Euleriano** (recorre todas las aristas una vez, cerrado): existe ⇔ conexo y todos los nodos con **grado par**. Optimización: cartero chino (fácil).
- **Hamiltoniano** (pasa por todos los nodos una vez): optimización = viajante (TSP), **NP-duro**.
- **Matriz de incidencia nodo-arco**: una fila por nodo, una columna por arco; **+1 en el nodo donde sale** el arco, **−1 donde llega**, 0 en el resto.

---

## Paso 1: dibujar la red con flujos

Cada **arco** k lleva tres números **(l, u, c)**: cota inferior, capacidad y coste por unidad.

Cada nodo puede tener un **flujo externo** [e]: positivo si entra a la red (oferta), negativo si sale (demanda).

**Eliminar los flujos externos** (para que todo sea "circulación"):

- Opción 1: crear un nodo nuevo, con un arco nuevo → i para cada flujo externo positivo, y un arco i → nuevo para cada negativo. Los parámetros del arco salen del flujo externo.
- Opción 2 (camino más corto): un **arco de vuelta** del destino al origen con (1, 1, 0).

### Ejemplo principal: pregunta 5 del examen pasado

Ir de S a T con estos costes: S→A 3, S→B 6, A→B 2, A→C 4, B→D 3, C→D 1, C→T 7, D→T 2.

- Cada arco: (0, 1, c) (como mucho pasa una unidad; con costes ≥ 0 también valdría (0, ∞, c)).
- Flujos externos: [1] en S (entra una unidad) y [−1] en T (sale una unidad).
- Se eliminan con el arco de vuelta T → S con (1, 1, 0).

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

---

## Paso 2: formulación general del PFCM

MO~i~ = arcos que **salen** de i; MT~i~ = arcos que **llegan** a i.

```
mín  Σ c_k f_k                         (k ∈ M)
s.a. Σ_{k ∈ MO_i} f_k - Σ_{k ∈ MT_i} f_k = 0     para cada nodo i    (sale − entra = 0)
     l_k ≤ f_k ≤ u_k                    para cada arco k
```

- En forma matricial: mín c^T^f s.a. B̄f = 0, l ≤ f ≤ u (B̄ es la matriz de incidencia).
- Con flujos externos fijos e~i~ (sin eliminarlos): **sale − entra = e~i~**.

### Conservación en un nodo (lo que piden en el examen)

**Receta**: lista los arcos que salen del nodo (con +) y los que llegan (con −), e iguala a 0.

Nodo C del ejemplo: salen C→D y C→T; llega A→C.

**f~CD~ + f~CT~ − f~AC~ = 0**

---

## Paso 3: unimodularidad (por qué basta con un PL)

**Definiciones** (para escribirlas tal cual):

- Una matriz cuadrada entera A es **unimodular** si det A = ±1.
- Una matriz entera A es **totalmente unimodular (TU)** si **toda submatriz cuadrada** tiene determinante 0, 1 o −1.

**Resultados:**

1. Si A es TU y b es entero, **todas las soluciones básicas factibles** de Ax = b, x ≥ 0 son **enteras** (Prop. 4.4 y Corolario 4.1).
2. La **matriz de incidencia** de un grafo dirigido es TU (Prop. 4.5).
3. Por tanto, en un PFCM con capacidades y flujos externos enteros, toda SBF es entera (Prop. 4.6).

**Por qué importa (frase de examen):** "Los problemas de redes con datos enteros (asignación, transporte, camino más corto) se resuelven como **PL** con el símplex, sin ramificación y acotación: el óptimo que encuentra el símplex es un vértice y todos los vértices son enteros. Se puede sustituir f ∈ {0, 1} por 0 ≤ f ≤ 1."

---

## Paso 4: algoritmo de Dijkstra (camino más corto, costes ≥ 0)

**Notación**: π~i~ = mejor distancia conocida de S a i; e~i~ = predecesor; X = nodos fijados (definitivos).

1. **Inicio**: X = {S}, π~S~ = 0. Para el resto, π~i~ = c~Si~ (∞ si no hay arco) y e~i~ = S.
2. **Repetir**:
   - (i) elegir el nodo i **no fijado** con el **menor** π~i~;
   - (ii) fijarlo (añadirlo a X);
   - (iii) para cada j no fijado: si π~i~ + c~ij~ < π~j~, actualizar π~j~ = π~i~ + c~ij~ y e~j~ = i.
3. **Parar** cuando estén todos fijados. El camino se reconstruye **hacia atrás** con los predecesores.

### Ejemplo (pregunta 5c del examen)

| Paso | Se fija | π~S~ | π~A~ | π~B~ | π~C~ | π~D~ | π~T~ |
|---|---|---|---|---|---|---|---|
| Inicio | S | **0** | 3 (S) | 6 (S) | ∞ | ∞ | ∞ |
| 1 | A (3) | | **3** | 5 (A) ← 3+2 < 6 | 7 (A) | ∞ | ∞ |
| 2 | B (5) | | | **5** | 7 (A) | 8 (B) | ∞ |
| 3 | C (7) | | | | **7** | 8 (B) (7+1 = 8, empate) | 14 (C) |
| 4 | D (8) | | | | | **8** | 10 (D) ← 8+2 < 14 |
| 5 | T (10) | | | | | | **10** |

Hacia atrás: T ← D ← B ← A ← S.

**Camino óptimo: S → A → B → D → T, coste 10.**

**Observación que suma puntos**: en el paso 3 hay un **empate** en D (7 + 1 = 8). Así que S → A → C → D → T (3 + 4 + 1 + 2 = 10) **también es óptimo**.

**Ojo**: Dijkstra **no** sirve con costes negativos.

### El dual del camino más corto (por si lo preguntan)

máx π~T~ − π~S~ s.a. π~j~ − π~i~ ≤ c~ij~ para cada arco (i, j), con π~S~ = 0.

Interpretación: π~i~ es el precio de un billete de autobús de S a i; ningún "bus hasta i + taxi de i a j" puede salir más barato que el bus directo a j. **Las etiquetas finales de Dijkstra son la solución de este dual.**

---

## Paso 5: los casos particulares del PFCM

| Problema | Formulación | Detalle |
|---|---|---|
| **Transporte** (orígenes con oferta s~i~, destinos con demanda d~j~) | mín Σ c~ij~f~ij~; Σ~j~ f~ij~ ≤ s~i~; Σ~i~ f~ij~ = d~j~; f ≥ 0 | Factible solo si Σ s~i~ ≥ Σ d~j~ |
| **Asignación** (n personas, n tareas) | Σ~j~ x~ij~ = 1; Σ~i~ x~ij~ = 1; 0 ≤ x ≤ 1 | Por TU no hace falta pedir binarias. Si no cuadran los tamaños, añadir ficticios con coste 0 |
| **Camino más corto** | e~S~ = 1, e~T~ = −1, f ∈ {0, 1} | Con costes ≥ 0 basta f ≥ 0 |
| **Flujo máximo** de S a T | máx F; conservación con +F en S, −F en T | Como PFCM: arco de vuelta T → S con (0, ∞, −1) y coste 0 en el resto |

### Ejemplo: transporte (Boletín PFCM 2)

Almacenes A~1~ (4), A~2~ (2), A~3~ (3); ventas V~1~, V~2~, V~3~ con demanda 3 cada una. Costes: A~1~V~1~ 3, A~1~V~2~ 1, A~2~V~1~ 4, A~2~V~2~ 2, A~3~V~2~ 3, A~3~V~3~ 3 (el resto no existe).

```
mín  3f11 + f12 + 4f21 + 2f22 + 3f32 + 3f33
s.a. f11 + f12 ≤ 4         (oferta A1)
     f21 + f22 ≤ 2         (oferta A2)
     f32 + f33 ≤ 3         (oferta A3)
     f11 + f21 = 3         (demanda V1)
     f12 + f22 + f32 = 3   (demanda V2)
     f33 = 3               (demanda V3)
     f ≥ 0
```

Como red: un nodo fuente con arcos (0, s~i~, 0) a cada almacén, arcos almacén → venta (0, ∞, c), arcos venta → sumidero (3, 3, 0) y un arco de vuelta.

**Óptimo: coste 23**, con f~11~ = 1, f~12~ = 3, f~21~ = 2, f~33~ = 3.

### Ejemplo: asignación (Boletín PFCM 5)

Tres proyectos, cuatro contratistas (cada uno, como mucho un proyecto). x~pc~ = 1 si el proyecto p va al contratista c.

- Cada proyecto, un contratista: Σ~c~ x~pc~ = 1.
- Cada contratista, como mucho un proyecto: Σ~p~ x~pc~ ≤ 1 (o añadir un proyecto ficticio con coste 0 y poner "= 1").
- **Óptimo: P1→B, P2→A, P3→D, total 54 mil €.**

---

## Resumen para el examen

1. **Arco**: (l, u, c). **Flujo externo**: [e], + entra, − sale; se elimina con nodo nuevo o arco de vuelta.
2. **PFCM**: mín Σ c~k~f~k~ s.a. **sale − entra = 0** en cada nodo, l ≤ f ≤ u.
3. **Conservación en un nodo**: + los que salen, − los que llegan.
4. **TU**: toda submatriz cuadrada con det ∈ {0, ±1}. Incidencia ⇒ TU ⇒ SBF enteras ⇒ se resuelve como PL.
5. **Dijkstra**: fijar el menor π, actualizar vecinos, tabla por iteraciones, reconstruir hacia atrás, **señalar empates**. Solo costes ≥ 0.
6. Saber escribir **transporte** y **asignación** como PL.

## Preguntas

**1. ¿El signo de la conservación es "sale − entra" o "entra − sale"?**

En los apuntes es **sale − entra = 0** (o = e~i~ con flujo externo). Con "= 0" da igual, pero con flujos externos el signo importa: mantén siempre la convención de los apuntes.

**2. ¿Por qué en asignación no hace falta pedir variables binarias?**

La matriz de restricciones es TU y el lado derecho es entero, así que todas las SBF son 0/1. Basta con 0 ≤ x ≤ 1 y el símplex devuelve una asignación entera.

**3. En Dijkstra, ¿puedo actualizar un nodo que ya está fijado?**

No. Una vez fijado, su etiqueta es definitiva (por eso hacen falta costes ≥ 0).

**4. ¿Qué hago si en Dijkstra hay empate al elegir el siguiente nodo?**

Coge cualquiera (por ejemplo, el de menor índice); el resultado final es el mismo. Pero apunta los empates en las **actualizaciones**: indican caminos óptimos alternativos.

**5. ¿Cómo convierto el flujo máximo en un PFCM?**

Arco de vuelta T → S con capacidad ∞ y coste −1, y coste 0 en todos los demás. Minimizar el coste equivale a maximizar el flujo que vuelve, que es el que ha pasado por la red.

**6. ¿Qué pongo en la oferta del transporte, "≤" o "="?**

"≤" si la oferta total supera a la demanda (puede sobrar); "=" solo si están equilibradas.
