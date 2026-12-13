"""Tarea #20 - Ventana principal: botones para cargar CSV, elegir columnas y
crear el modelo, con mensajes de éxito y error."""

import tkinter as tk
from tkinter import filedialog, messagebox, ttk

import pandas as pd

from src.gui.ventana_info import VentanaInfo
from src.modelo.modelo_series import ResultadoModelo, cargar_csv, crear_modelo


class VentanaPrincipal(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Predicción de demanda eléctrica")
        self.geometry("520x300")

        self.datos: pd.DataFrame | None = None
        self.resultado: ResultadoModelo | None = None

        marco = ttk.Frame(self, padding=15)
        marco.pack(fill="both", expand=True)
        marco.columnconfigure(1, weight=1)

        # 1. Cargar CSV
        ttk.Button(marco, text="Cargar CSV", command=self.cargar).grid(row=0, column=0, sticky="w")
        self.lbl_fichero = ttk.Label(marco, text="Ningún fichero cargado")
        self.lbl_fichero.grid(row=0, column=1, sticky="w", padx=10)

        # 2. Elegir columnas
        ttk.Label(marco, text="Columna de fecha:").grid(row=1, column=0, sticky="w", pady=(15, 5))
        self.cmb_fecha = ttk.Combobox(marco, state="disabled")
        self.cmb_fecha.grid(row=1, column=1, sticky="ew", padx=10, pady=(15, 5))

        ttk.Label(marco, text="Columna a predecir:").grid(row=2, column=0, sticky="w", pady=5)
        self.cmb_objetivo = ttk.Combobox(marco, state="disabled")
        self.cmb_objetivo.grid(row=2, column=1, sticky="ew", padx=10, pady=5)

        # 3. Crear modelo / ver información
        botones = ttk.Frame(marco)
        botones.grid(row=3, column=0, columnspan=2, pady=15)
        self.btn_crear = ttk.Button(
            botones, text="Crear modelo", command=self.crear, state="disabled"
        )
        self.btn_crear.pack(side="left", padx=5)
        self.btn_info = ttk.Button(
            botones, text="Información del modelo", command=self.mostrar_info, state="disabled"
        )
        self.btn_info.pack(side="left", padx=5)

        # Barra de estado
        self.lbl_estado = ttk.Label(marco, text="", foreground="gray")
        self.lbl_estado.grid(row=4, column=0, columnspan=2, sticky="w")

    def _estado(self, texto: str, color: str = "gray") -> None:
        self.lbl_estado.config(text=texto, foreground=color)

    def cargar(self) -> None:
        ruta = filedialog.askopenfilename(
            title="Selecciona un fichero CSV",
            filetypes=[("Ficheros CSV", "*.csv"), ("Todos los ficheros", "*.*")],
        )
        if not ruta:
            return
        try:
            self.datos = cargar_csv(ruta)
        except Exception as exc:  # noqa: BLE001 - se muestra cualquier error al usuario
            self.datos = None
            self._estado("Error al cargar el CSV", "red")
            messagebox.showerror("Error", f"No se pudo cargar el fichero:\n{exc}")
            return

        columnas = list(self.datos.columns)
        for cmb in (self.cmb_fecha, self.cmb_objetivo):
            cmb.config(values=columnas, state="readonly")
        self.cmb_fecha.set(columnas[0])
        self.cmb_objetivo.set(columnas[1] if len(columnas) > 1 else columnas[0])
        self.btn_crear.config(state="normal")
        self.btn_info.config(state="disabled")
        self.resultado = None

        nombre = ruta.replace("\\", "/").split("/")[-1]
        self.lbl_fichero.config(text=nombre)
        self._estado(f"{len(self.datos)} filas y {len(columnas)} columnas cargadas", "green")
        messagebox.showinfo("Éxito", f"Fichero '{nombre}' cargado correctamente.")

    def crear(self) -> None:
        if self.datos is None:
            messagebox.showerror("Error", "Primero tienes que cargar un CSV.")
            return
        self._estado("Entrenando modelo...")
        self.update_idletasks()
        try:
            self.resultado = crear_modelo(
                self.datos, self.cmb_fecha.get(), self.cmb_objetivo.get()
            )
        except Exception as exc:  # noqa: BLE001
            self.resultado = None
            self.btn_info.config(state="disabled")
            self._estado("Error al crear el modelo", "red")
            messagebox.showerror("Error", f"No se pudo crear el modelo:\n{exc}")
            return

        self.btn_info.config(state="normal")
        mape = self.resultado.metricas["MAPE (%)"]
        self._estado(f"Modelo creado. MAPE = {mape:.2f} %", "green")
        messagebox.showinfo("Éxito", f"Modelo creado correctamente.\nMAPE = {mape:.2f} %")

    def mostrar_info(self) -> None:
        if self.resultado is not None:
            VentanaInfo(self, self.resultado)
