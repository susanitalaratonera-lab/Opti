# Tarea #18 – Investigación de librerías gráficas de Python

## Objetivo
Elegir la librería con la que construir la interfaz gráfica de la aplicación de
predicción de series temporales (cargar CSV, elegir columnas, crear, guardar,
cargar y reentrenar modelos, y ver sus métricas).

## Opciones analizadas

| Librería | Tipo | Instalación | Ventajas | Inconvenientes |
|---|---|---|---|---|
| **Tkinter** (+ ttk) | Escritorio | Viene con Python | Sin dependencias, sencilla, multiplataforma, se integra con Matplotlib (`FigureCanvasTkAgg`) | Aspecto algo anticuado |
| PyQt6 / PySide6 | Escritorio | `pip install pyside6` | Muy completa y profesional, Qt Designer | Curva de aprendizaje alta, licencia (PyQt es GPL) |
| Kivy | Escritorio / móvil | `pip install kivy` | Táctil, móvil | Estilo propio poco habitual en escritorio, más complejo |
| Dear PyGui | Escritorio (GPU) | `pip install dearpygui` | Rápida, buenos gráficos | Comunidad más pequeña, menos documentación |
| Streamlit | Web | `pip install streamlit` | Muy rápida para prototipos de datos | Es una web, no una ventana; poco control del flujo de ventanas |

## Criterios
1. Que todo el equipo pueda empezar ya (curva de aprendizaje baja).
2. Que no requiera instalar nada extra (menos problemas en la Sprint Review).
3. Que permita incrustar gráficas de Matplotlib para visualizar series y predicciones.
4. Que tenga buena documentación en español e inglés.

## Decisión
Se elige **Tkinter (con los widgets `ttk`)** y **Matplotlib** para las gráficas.
Cumple los cuatro criterios; si en sprints futuros se necesita una interfaz más
avanzada, la lógica (carpetas `src/data` y el módulo de modelos) está separada de la
vista (`src/ui`), por lo que se podría migrar a PySide6 sin reescribir el modelo.

## Referencias
- https://docs.python.org/3/library/tkinter.html
- https://docs.python.org/3/library/tkinter.ttk.html
- https://matplotlib.org/stable/gallery/user_interfaces/embedding_in_tk_sgskip.html
