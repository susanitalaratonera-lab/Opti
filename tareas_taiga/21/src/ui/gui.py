"""Interfaz gráfica principal de la aplicación (Tkinter).

Permite cargar un CSV, elegir la columna de fecha y la de demanda, separar
los datos en entrenamiento y test, crear el modelo y ver su información.

Usa las funciones de datos de src/data y las del módulo de modelos.
"""

import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from pathlib import Path

import pandas as pd

from src.data import preprocessing as pp
from src.data.loader import CSVLoadError, load_csv
from src.data.selection import SelectionError, select_columns
from src.data.splitter import InsufficientDataError, split_temporal
from src.ui.ventana_info import VentanaInfo

TITULO = "Previsión de demanda eléctrica - Grupo M"
ERRORES_DATOS = (
    CSVLoadError,
    pp.PreprocessingError,
    SelectionError,
    InsufficientDataError,
    ValueError,
)


def preparar_datos(df: pd.DataFrame, col_fecha: str, col_objetivo: str,
                   dias_train: int, dias_test: int):
    """Aplica el preprocesado del equipo y devuelve (X_train, X_test, y_train, y_test)."""
    if col_fecha == col_objetivo:
        raise ValueError("La columna de fecha y la de demanda deben ser distintas.")
    if pd.api.types.is_numeric_dtype(df[col_fecha]):
        raise ValueError(f"La columna '{col_fecha}' es numérica, no contiene fechas.")

    datos = pp.parse_datetime_index(df, col_fecha)
    datos = pp.convert_numeric(datos, [col_objetivo])
    datos = select_columns(datos, col_objetivo)
    datos = pp.drop_missing(datos)
    datos["paso"] = range(len(datos))  # paso temporal: 0, 1, 2, ...

    split = split_temporal(datos, pd.DateOffset(days=dias_train),
                           pd.DateOffset(days=dias_test))
    return (split.train[["paso"]], split.test[["paso"]],
            split.train["demanda"], split.test["demanda"])


def cargar_modulo_modelo():
    """Devuelve el módulo de modelos (lo implementa el responsable de modelos)."""
    from src import modelo  # noqa: PLC0415 - se importa al usarlo
    return modelo


class VentanaPrincipal(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title(TITULO)
        self.geometry("560x330")

        self.df: pd.DataFrame | None = None
        self.modelo = None
        self.metricas: dict = {}
        self.col_objetivo = ""

        marco = ttk.Frame(self, padding=15)
        marco.pack(fill="both", expand=True)
        marco.columnconfigure(1, weight=1)

        # 1. Cargar CSV
        ttk.Button(marco, text="Cargar CSV", command=self.cargar).grid(
            row=0, column=0, sticky="w")
        self.lbl_fichero = ttk.Label(marco, text="Ningún fichero cargado")
        self.lbl_fichero.grid(row=0, column=1, sticky="w", padx=10)

        # 2. Elegir columnas
        ttk.Label(marco, text="Columna de fecha:").grid(
            row=1, column=0, sticky="w", pady=(15, 5))
        self.cmb_fecha = ttk.Combobox(marco, state="disabled")
        self.cmb_fecha.grid(row=1, column=1, sticky="ew", padx=10, pady=(15, 5))

        ttk.Label(marco, text="Columna de demanda:").grid(row=2, column=0, sticky="w")
        self.cmb_objetivo = ttk.Combobox(marco, state="disabled")
        self.cmb_objetivo.grid(row=2, column=1, sticky="ew", padx=10, pady=5)

        # 3. Ventanas de entrenamiento y test
        ventanas = ttk.Frame(marco)
        ventanas.grid(row=3, column=0, columnspan=2, sticky="w", pady=5)
        ttk.Label(ventanas, text="Días de entrenamiento:").pack(side="left")
        self.spn_train = ttk.Spinbox(ventanas, from_=1, to=3650, width=6)
        self.spn_train.set(28)
        self.spn_train.pack(side="left", padx=(5, 20))
        ttk.Label(ventanas, text="Días de test:").pack(side="left")
        self.spn_test = ttk.Spinbox(ventanas, from_=1, to=3650, width=6)
        self.spn_test.set(7)
        self.spn_test.pack(side="left", padx=5)

        # 4. Crear modelo / ver información
        botones = ttk.Frame(marco)
        botones.grid(row=4, column=0, columnspan=2, pady=15)
        self.btn_crear = ttk.Button(botones, text="Crear modelo",
                                    command=self.crear, state="disabled")
        self.btn_crear.pack(side="left", padx=5)
        self.btn_info = ttk.Button(botones, text="Información del modelo",
                                   command=self.mostrar_info, state="disabled")
        self.btn_info.pack(side="left", padx=5)

        # Barra de estado
        self.lbl_estado = ttk.Label(marco, text="", foreground="gray")
        self.lbl_estado.grid(row=5, column=0, columnspan=2, sticky="w")

    def _estado(self, texto: str, color: str = "gray") -> None:
        self.lbl_estado.config(text=texto, foreground=color)

    def _error(self, titulo: str, exc: Exception) -> None:
        self._estado(titulo, "red")
        messagebox.showerror("Error", f"{titulo}:\n{exc}")

    def cargar(self) -> None:
        ruta = filedialog.askopenfilename(
            title="Selecciona un fichero CSV",
            filetypes=[("Ficheros CSV", "*.csv"), ("Todos los ficheros", "*.*")],
        )
        if not ruta:
            return
        try:
            self.df = load_csv(ruta)
        except CSVLoadError as exc:
            self.df = None
            self.btn_crear.config(state="disabled")
            self._error("No se pudo cargar el CSV", exc)
            return

        columnas = list(self.df.columns)
        for cmb in (self.cmb_fecha, self.cmb_objetivo):
            cmb.config(values=columnas, state="readonly")
        self.cmb_fecha.set(columnas[0])
        self.cmb_objetivo.set(columnas[1])
        self.btn_crear.config(state="normal")
        self.btn_info.config(state="disabled")
        self.modelo = None

        nombre = Path(ruta).name
        self.lbl_fichero.config(text=nombre)
        self._estado(f"{len(self.df)} filas y {len(columnas)} columnas cargadas", "green")
        messagebox.showinfo("Éxito", f"Fichero '{nombre}' cargado correctamente.")

    def crear(self) -> None:
        if self.df is None:
            messagebox.showerror("Error", "Primero tienes que cargar un CSV.")
            return
        self.btn_info.config(state="disabled")
        self.modelo = None
        self._estado("Preparando datos y entrenando el modelo...")
        self.update_idletasks()

        try:
            x_train, x_test, y_train, y_test = preparar_datos(
                self.df, self.cmb_fecha.get(), self.cmb_objetivo.get(),
                int(self.spn_train.get()), int(self.spn_test.get()))
        except ERRORES_DATOS as exc:
            self._error("Los datos no son válidos", exc)
            return

        try:
            modelo_mod = cargar_modulo_modelo()
            self.modelo = modelo_mod.crear_modelo(x_train, y_train)
            self.metricas = modelo_mod.evaluar_modelo(self.modelo, x_test, y_test)
        except (ImportError, NotImplementedError):
            self.modelo = None
            self._error("No se pudo crear el modelo",
                        Exception("El módulo de modelos todavía no está implementado."))
            return
        except ValueError as exc:
            self.modelo = None
            self._error("No se pudo crear el modelo", exc)
            return

        self.col_objetivo = self.cmb_objetivo.get()
        self.btn_info.config(state="normal")
        texto = ", ".join(f"{k} = {v:,.2f}" for k, v in self.metricas.items())
        self._estado(f"Modelo creado. {texto}", "green")
        messagebox.showinfo(
            "Éxito",
            f"Modelo creado correctamente.\n"
            f"Entrenamiento: {len(x_train)} filas | Test: {len(x_test)} filas\n{texto}")

    def mostrar_info(self) -> None:
        if self.modelo is None:
            return
        try:
            info = cargar_modulo_modelo().describir_modelo(
                self.modelo, ["paso"], self.col_objetivo)
        except NotImplementedError:
            messagebox.showerror(
                "Error", "La descripción del modelo todavía no está implementada.")
            return
        VentanaInfo(self, info, self.metricas)


def iniciar_app() -> None:
    """Crea la ventana principal y arranca la aplicación."""
    VentanaPrincipal().mainloop()
