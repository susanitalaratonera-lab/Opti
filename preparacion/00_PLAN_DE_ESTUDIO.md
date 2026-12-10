# Plan de preparación — Optimización Matemática (GIA, USC)

Material analizado: los 7 temas (transparencias 2026-27), los 7 boletines y el examen final del curso pasado.

## 1. Cómo es el examen (según el del curso pasado)

| Preg. | Puntos | Qué se pedía | Tema |
|---|---|---|---|
| 1 | 1 | Definir variable de holgura, problema primal y problema dual. Enunciar el teorema de holguras complementarias | **T3** |
| 2 | 1,25 | Dibujar una región factible (4 inecuaciones) y maximizar una función lineal | T2 / **T3** |
| 3 | 2,75 | Tabla del símplex: completarla, ver si es óptima, $B$ y $B^{-1}$, holguras complementarias con el dual, cambio de un coste | **T3** |
| 4a | 0,5 | Definir matriz unimodular / totalmente unimodular y decir por qué importa en el PFCM | **T5** |
| 4b | 0,5 | Reformulación lineal de la regresión por desviaciones absolutas ($L_1$) | **T7** |
| 5 | 1,5 | Red con costes: dibujar la red de flujo, formular el PFCM, conservación en un nodo, Dijkstra | **T5** |
| 6 | 2,5 | Problema no lineal: factibilidad, interior/frontera, puntos KKT y multiplicadores, optimalidad, sensibilidad | **T6** |

**Peso aproximado por tema:**

```
T3 Programación lineal      ██████████████████████████  ≈ 5 puntos (50 %)
T6 No lineal / KKT          █████████████               2,5
T5 Redes                    ██████████                  2
T7 Optimización y ML        ███                         0,5
T1, T2, T4                  (no aparecieron solos, pero se usan: convexidad, gráfico, B&B…)
```

Conclusiones:

1. **El examen es sobre todo práctico y de cálculo a mano**: símplex con tabla, dualidad y sensibilidad, KKT, Dijkstra y gráficos. No hay Pyomo en el examen escrito, aunque los boletines lo usen.
2. **La teoría que se pregunta son definiciones y enunciados cortos**: holgura, primal/dual, holguras complementarias, unimodularidad… Hay que saberlos **de memoria y con precisión**.
3. **Tema 4 (entera) no salió**, pero tiene boletín propio (ramificación y acotación y modelado con binarias). Es un candidato claro para sustituir alguna pregunta este año. No lo dejes.
4. **Tema 7** puede salir como teoría corta: reformulaciones lineales, SVM y su dual, o el método del gradiente.

## 2. Orden recomendado (tema por tema)

| Sesión | Tema | Guía | Prioridad |
|---|---|---|---|
| 1 | T1 Introducción y convexidad | [01_Tema1](01_Tema1_Introduccion_y_convexidad.md) | Media (base para T3 y T6) |
| 2 | T2 Modelización y optimización sin restricciones | [02_Tema2](02_Tema2_Modelizacion_y_sin_restricciones.md) | Media-baja |
| 3-4-5 | **T3 Programación lineal** | [03_Tema3](03_Tema3_Programacion_Lineal.md) | **MÁXIMA** |
| 6 | T4 Programación entera | [04_Tema4](04_Tema4_Programacion_Entera.md) | Media |
| 7 | **T5 Redes** | [05_Tema5](05_Tema5_Redes.md) | Alta |
| 8-9 | **T6 No lineal (KKT)** | [06_Tema6](06_Tema6_No_Lineal_KKT.md) | **MUY ALTA** |
| 10 | T7 Optimización y ML | [07_Tema7](07_Tema7_Optimizacion_y_ML.md) | Media |
| 11 | **Simulacro**: examen del curso pasado sin mirar la solución, con tiempo | [EXAMEN resuelto](EXAMEN_curso_pasado_RESUELTO.md) | — |

Cada guía tiene la misma estructura:

1. **Qué cae y cómo**: relación con el examen.
2. **Teoría imprescindible**: definiciones y teoremas para memorizar.
3. **Recetas**: los métodos paso a paso.
4. **Ejercicios resueltos**, sacados de los boletines y verificados numéricamente.
5. **Errores típicos.**
6. **Autoevaluación**, con las soluciones plegadas.
7. **Qué ejercicios del boletín hacer**, por orden de prioridad.

## 3. Método de trabajo para cada tema

1. Lee la guía con las transparencias al lado (las guías siguen su notación).
2. Rehaz **a mano** los ejercicios resueltos sin mirar la solución.
3. Haz la autoevaluación. Si fallas una pregunta, vuelve a la sección de teoría correspondiente.
4. Haz los ejercicios del boletín marcados con ⭐.
5. Al terminar todos los temas, haz el simulacro con el examen del curso pasado (unas 3 horas, sin apuntes) y corrígete con la solución.

## 4. Chuleta de convenciones (¡ojo, que restan puntos!)

- **El símplex del curso MINIMIZA** y usa $z_j - c_j$:
  - la tabla es óptima si **todos** los $z_j - c_j \le 0$;
  - entra la variable con mayor $z_j - c_j > 0$ (regla de Dantzig);
  - sale la de menor cociente $\bar b_i / y_{ik}$ con $y_{ik} > 0$;
  - un problema de maximizar se pasa a minimizar cambiando de signo los costes ($\max cx = -\min -cx$).
- $B^{-1}$ está en la tabla **debajo de las columnas que al principio formaban la identidad** (holguras o artificiales).
- Precios sombra: $\bar\pi = c_B B^{-1}$. Con restricciones "$\le$", son los $z_j - c_j$ de las holguras.
- **KKT del curso**: el problema se escribe como $\min f$, $g_i \le 0$, $h_j = 0$, y la condición es $\nabla f + \sum u_i \nabla g_i + \sum v_j \nabla h_j = 0$, con $u_i \ge 0$, $u_i g_i = 0$ y $v_j$ libre.
- **Dijkstra** solo vale con costes **no negativos**.
