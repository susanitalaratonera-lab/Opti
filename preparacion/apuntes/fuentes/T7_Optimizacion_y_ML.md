# TEMA 7 — Optimización y aprendizaje automático: linealizaciones, gradiente y SVM

Mismo formato que los apuntes del Tema 3. En el examen pasado fue la pregunta 4b (0,5 puntos): **reformular como PL la regresión por desviaciones absolutas (L~1~)**. Lo más probable este año: una **linealización** (valor absoluto, mín-máx, máx-mín), preguntas cortas sobre el **gradiente / SGD** o sobre **SVM**.

## 0. Qué es y para qué sirve

Entrenar un modelo de ML es **resolver un problema de optimización**: elegir los parámetros que minimizan el error. Este tema enseña tres cosas:

1. Que algunos problemas que **parecen no lineales** (valores absolutos, máximos, mínimos) se pueden convertir en **PL** con un truco de variables auxiliares, y entonces se resuelven con el símplex.
2. Cómo funciona el **método del gradiente** (y el estocástico), que es lo que se usa para entrenar redes.
3. Cómo se plantea una **SVM** como problema convexo y por qué su dual es tan útil.

---

## PARTE 1: LINEALIZACIONES (lo más probable en el examen)

### La tabla que hay que saberse

| Elemento no lineal | Se reescribe como | Cuándo vale |
|---|---|---|
| \|f(x)\| ≤ b (restricción) | f(x) ≤ b **y** −f(x) ≤ b | Siempre |
| mín Σ c~j~\|x~j~\| | x~j~ = x~j~^+^ − x~j~^−^, \|x~j~\| = x~j~^+^ + x~j~^−^, x^±^ ≥ 0 | **c~j~ > 0** |
| mín \|f(x)\| (en el objetivo) | mín t s.a. t ≥ f(x), t ≥ −f(x) | Al minimizar |
| **mín máx** {f~1~, …, f~s~} | mín z s.a. z ≥ f~i~ para todo i | Al **minimizar** |
| **máx mín** {f~1~, …, f~s~} | máx z s.a. z ≤ f~i~ para todo i | Al **maximizar** |
| mín (máx~i~ f~i~ + máx~j~ g~j~) | mín z~1~ + z~2~ s.a. z~1~ ≥ f~i~, z~2~ ≥ g~j~ | s + t restricciones (no s·t) |
| \|f(x)\| ≥ b (restricción) | **No es convexa**: necesita una binaria y: f ≥ b − My y −f ≥ b − M(1 − y) | Solo con entera |

**La idea de fondo**: una variable auxiliar z que "empuja" contra varias cotas. Si minimizas z y z tiene que ser ≥ todas las f~i~, en el óptimo z se queda pegada a la mayor: z = máx f~i~.

**Cuándo NO funciona**: maximizar un valor absoluto (o minimizar −\|x\|) o máx-máx / mín-mín. Ahí la función es cóncava donde haría falta convexa, y el truco falla.

### Receta

1. Identifica el elemento no lineal y si está en el **objetivo** o en una **restricción**.
2. Introduce la variable auxiliar (t, z, o x^+^ / x^−^) y escribe las restricciones de la tabla.
3. Comprueba que el sentido es el bueno (mín con "≥", máx con "≤").
4. Las variables originales que puedan ser negativas quedan **libres**.

### Ejemplo principal: regresión L~1~ (pregunta 4b del examen)

Datos (x~i~, y~i~), i ∈ N; parámetros β~p~, p ∈ P. Residuo r~i~ = y~i~ − Σ~p~ β~p~x~ip~.

**Problema original**: mín Σ~i~ \|y~i~ − Σ~p~ β~p~x~ip~\| (no lineal por el valor absoluto).

**Paso 1**: el valor absoluto está en el objetivo, sumado con coeficiente +1 > 0 ⇒ vale el truco x^+^ − x^−^.

**Paso 2**: por cada residuo, dos variables r~i~^+^, r~i~^−^ ≥ 0 (parte positiva y negativa):

```
mín  Σ_i (r_i⁺ + r_i⁻)
s.a. r_i⁺ - r_i⁻ = y_i - Σ_p β_p x_ip      para cada i
     r_i⁺, r_i⁻ ≥ 0,    β_p libres
```

**Paso 3 (por qué funciona)**: como se minimiza r^+^ + r^−^ con coeficientes positivos, en el óptimo una de las dos vale 0, y entonces r^+^ + r^−^ = \|r\|.

**Alternativa equivalente**: mín Σ e~i~ s.a. e~i~ ≥ r~i~ y e~i~ ≥ −r~i~.

### Regresión L~∞~ (la desviación máxima)

mín máx~i~ \|r~i~\| ⇒ **mín z** s.a. z ≥ y~i~ − Σ β~p~x~ip~ y z ≥ −(y~i~ − Σ β~p~x~ip~) para todo i.

| Norma | Problema | Tipo |
|---|---|---|
| L~2~ (mínimos cuadrados) | mín Σ r~i~^2^ | Convexo; fórmula cerrada β = (X^T^X)^−1^X^T^y |
| L~1~ | mín Σ \|r~i~\| | **Linealizable** |
| L~∞~ | mín máx \|r~i~\| | **Linealizable** |

### Ejercicios del boletín de linealización (resueltos)

**P1a.** mín máx{x, y} s.a. x + y ≤ 10, x, y ≥ 0
⇒ mín z s.a. z ≥ x, z ≥ y, x + y ≤ 10, x, y ≥ 0.

**P1b.** máx mín{3x + y, 2y} s.a. x + 2y ≥ 8, y ≤ 5
⇒ máx z s.a. z ≤ 3x + y, z ≤ 2y, x + 2y ≥ 8, y ≤ 5. (Óptimo z = 10, con y = 5 y x ≥ 5/3.)

**P2a.** mín \|x − 3\| + \|y + 2\| s.a. x + y = 1, x ≥ 0
⇒ mín a^+^ + a^−^ + b^+^ + b^−^ s.a. x − 3 = a^+^ − a^−^, y + 2 = b^+^ − b^−^, x + y = 1, x ≥ 0, a^±^, b^±^ ≥ 0 (y libre).

**P2b.** mín \|x − y\| con 0 ≤ x, y ≤ 10
⇒ mín t s.a. t ≥ x − y, t ≥ y − x, 0 ≤ x, y ≤ 10.

**P3a.** \|x − y\| ≤ 3 ⇒ x − y ≤ 3 y −x + y ≤ 3.

**P3b.** \|2x − 3y\| ≥ 5 ⇒ **no es convexa** (es "una cosa **o** la otra"). Opciones:

- con binaria: 2x − 3y ≥ 5 − My y −2x + 3y ≥ 5 − M(1 − y);
- o resolver los dos PL (2x − 3y ≥ 5, y 3y − 2x ≥ 5) y quedarse con el mejor.

**P4a.** mín \|x − y\| + máx{x, 2y} s.a. x ≤ 10, x, y ≥ 0
⇒ mín t~1~ + t~2~ s.a. t~1~ ≥ x − y, t~1~ ≥ y − x, t~2~ ≥ x, t~2~ ≥ 2y, x ≤ 10, x, y ≥ 0.

**Ejemplo de las transparencias**: "la diferencia entre anuncios de TV + radio e internet + prensa no supera 5" ⇒ \|x~1~ + x~2~ − x~3~ − x~4~\| ≤ 5 ⇒ x~1~ + x~2~ − x~3~ − x~4~ ≤ 5 y −x~1~ − x~2~ + x~3~ + x~4~ ≤ 5.

---

## PARTE 2: MÉTODO DEL GRADIENTE (máximo descenso)

### El algoritmo

1. Punto inicial x^0^, tolerancia ε.
2. Dirección de máximo descenso: **d = −∇f(x^t^)**.
3. Nuevo punto: **x^t+1^ = x^t^ − λ~t~ ∇f(x^t^)** (λ = tamaño del paso o *learning rate*).
4. Parar si ‖∇f‖ < ε.

### El paso λ es la clave

| Paso | Qué pasa (ejemplo f = x^2^ desde x = 10) |
|---|---|
| Muy pequeño (λ = 0,005) | Converge, pero **muy lento** |
| Adecuado (λ = 0,2) | Converge rápido |
| Muy grande (λ = 0,8) | **Oscila** (y si es mayor que 1, diverge) |

Con *line search* se elige el λ que minimiza f(x + λd) (es lo que se hizo en el Tema 2), aunque en ML no suele compensar.

**Ventajas**: sencillo, flexible, escalable. **Inconvenientes**: zigzag, convergencia lenta (como mucho lineal), sensible al paso, se puede quedar en óptimos locales.

### En ML: regresión lineal con error cuadrático

Error: E(w, b) = (1/n) Σ ½(f(x~i~) − y~i~)^2^, con f(x) = w·x + b. Actualización:

- w~j~ ← w~j~ − λ · (1/n) Σ~i~ (f(x~i~) − y~i~) x~ij~
- b ← b − λ · (1/n) Σ~i~ (f(x~i~) − y~i~)

### Gradiente estocástico (SGD)

En cada iteración se usa solo una **muestra** S^t^ de los datos (un *minibatch*):

w^t+1^ = w^t^ − λ~t~ · (1/\|S^t^\|) · (suma de ∇Q~i~(w^t^) para las i de la muestra S^t^)

| Ventajas | Inconvenientes |
|---|---|
| Cada iteración es mucho más barata | Es ruidoso |
| Con n grande, la muestra es representativa | Un outlier en la muestra lo desvía |
| El ruido ayuda a escapar de óptimos locales tempranos | |

Variantes: *momentum*, SGD promediado, AdaGrad, RMSProp.

---

## PARTE 3: SVM (máquinas de vectores soporte)

### Paso 1: el planteamiento (datos separables)

- Etiquetas y~i~ ∈ {+1, −1}. Se busca un hiperplano w^T^x + b = 0 que las separe.
- **Normalización**: el punto más cercano cumple \|w^T^x + b\| = 1. Entonces todos cumplen **y~i~(w^T^x^i^ + b) ≥ 1**.
- La distancia del punto más cercano al hiperplano (el **margen**) es 1/‖w‖. **Maximizar el margen = minimizar ‖w‖^2^.**

**Primal:**

```
mín  ½ wᵀw
s.a. yᵢ (wᵀxⁱ + b) ≥ 1     para cada observación i
```

Es **convexo** (objetivo cuadrático estrictamente convexo, restricciones lineales) ⇒ el óptimo global es **único**.

### Paso 2: deducir el dual

1. **Lagrangiana** (multiplicadores u~i~ ≥ 0):
   L = ½w^T^w − Σ~i~ u~i~ [y~i~(w^T^x^i^ + b) − 1]
2. **Derivar e igualar a 0**:
   - respecto a b: **Σ u~i~y~i~ = 0** (el peso de los "+" y de los "−" es el mismo);
   - respecto a w: **w = Σ u~i~y~i~x^i^** (el vector normal es combinación de las observaciones).
3. **Sustituir** en L:

```
máx  Σ uᵢ − ½ Σᵢ Σⱼ uᵢ uⱼ yᵢ yⱼ (xⁱ)ᵀxʲ
s.a. Σ uᵢ yᵢ = 0,    u ≥ 0
```

Como el primal es convexo, no hay gap: da igual resolver uno u otro.

### Paso 3: vectores soporte y cómo se clasifica

- **Vectores soporte** = las observaciones con **u~i~ > 0**. Por holguras complementarias, **saturan** y~i~(w^T^x^i^ + b) = 1: son las más cercanas al hiperplano. **El hiperplano solo depende de ellas.**
- Se recupera w = Σ u~i~y~i~x^i^, y b despejando de cualquier restricción con u~i~ > 0.
- **Clasificar** un punto nuevo x^0^: signo de Σ u~i~y~i~ (x^i^)^T^x^0^ + b. El producto (x^i^)^T^x^0^ mide la "semejanza".

### Paso 4: si los datos no son separables

- **Margen suave**: se permite que algunos puntos violen el margen pagando: mín ½w^T^w + (M/l) Σ s~i~ s.a. y~i~(w^T^x^i^ + b) ≥ 1 − s~i~, s ≥ 0. En el dual aparece 0 ≤ u~i~ ≤ M/l.
- **Kernels**: sustituir (x^i^)^T^x^j^ por k(x^i^, x^j^) equivale a trabajar en un espacio de más dimensiones (riesgo: sobreajuste).

---

## Programación dinámica (solo la idea)

Resolver un problema por **etapas**, guardando los subproblemas para no resolverlos dos veces. Ingredientes: etapas, **estados**, **acciones** y **transiciones** (deterministas o probabilísticas, como en *reinforcement learning*).

---

## Resumen para el examen

1. **\|f\| ≤ b** → dos restricciones. **\|f\| ≥ b** → binaria (no convexo).
2. **mín Σ c\|x\|** con c > 0 → x = x^+^ − x^−^, \|x\| = x^+^ + x^−^.
3. **mín máx** → mín z, z ≥ cada f~i~. **máx mín** → máx z, z ≤ cada f~i~.
4. **L~1~**: mín Σ(r^+^ + r^−^), r^+^ − r^−^ = y − Σβx, β libre. **L~∞~**: mín z, −z ≤ r~i~ ≤ z.
5. **Gradiente**: x ← x − λ∇f; el paso es la clave. **SGD**: con muestras, más barato y ruidoso.
6. **SVM**: mín ½‖w‖^2^ s.a. y~i~(w^T^x^i^ + b) ≥ 1; dual con Σ u~i~y~i~ = 0 y w = Σ u~i~y~i~x^i^; vectores soporte = u~i~ > 0.

## Preguntas

**1. ¿Por qué el truco x^+^ − x^−^ necesita coeficientes positivos?**

Porque así al minimizar conviene que una de las dos partes sea 0, y entonces x^+^ + x^−^ = \|x\|. Con un coeficiente negativo, convendría hacer las dos enormes (por ejemplo, x^+^ = x^−^ = 1000 da x = 0 pero "\|x\|" = 2000), y el modelo no representaría el valor absoluto.

**2. ¿Por qué \|f\| ≥ b no se puede linealizar?**

Porque la región \|f\| ≥ b es "una zona **o** la otra" (dos trozos separados), que no es convexa. Un PL solo describe regiones convexas. Hace falta una variable binaria que elija el trozo.

**3. En la regresión L~1~, ¿por qué β es libre?**

Porque los coeficientes de la recta pueden ser negativos. Si pusieras β ≥ 0, estarías restringiendo el modelo.

**4. ¿Qué son los vectores soporte?**

Las observaciones con multiplicador u~i~ > 0. Están justo sobre el margen (saturan su restricción) y son las únicas que determinan el hiperplano: si quitas cualquier otra, la SVM no cambia.

**5. ¿Cuándo conviene resolver el dual de la SVM en vez del primal?**

El dual tiene una variable por observación y una sola restricción, y solo usa productos (x^i^)^T^x^j^, lo que permite usar **kernels**. El primal tiene una variable por característica. Con muchas características (o kernels), el dual.
