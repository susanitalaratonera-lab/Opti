"""Tarea #21 - Ventana de información: descripción del modelo, método,
hiperparámetros y métrica."""

import tkinter as tk
from tkinter import ttk

from src.modelo.modelo_series import ResultadoModelo


class VentanaInfo(tk.Toplevel):
    def __init__(self, padre: tk.Misc, resultado: ResultadoModelo) -> None:
        super().__init__(padre)
        self.title("Información del modelo")
        self.resizable(False, False)
        self.transient(padre)

        marco = ttk.Frame(self, padding=15)
        marco.pack(fill="both", expand=True)

        self._seccion(marco, "Descripción", resultado.descripcion)
        self._seccion(marco, "Método", resultado.metodo)
        self._seccion(
            marco,
            "Datos",
            f"Fecha: {resultado.columna_fecha} | Objetivo: {resultado.columna_objetivo}\n"
            f"Filas de entrenamiento: {resultado.n_entrenamiento} | "
            f"Filas de prueba: {resultado.n_prueba}",
        )
        self._tabla(marco, "Hiperparámetros", resultado.hiperparametros)
        self._tabla(
            marco,
            "Métricas (conjunto de prueba)",
            {k: f"{v:,.2f}" for k, v in resultado.metricas.items()},
        )

        ttk.Button(marco, text="Cerrar", command=self.destroy).pack(pady=(10, 0))

    @staticmethod
    def _seccion(padre: tk.Misc, titulo: str, texto: str) -> None:
        caja = ttk.LabelFrame(padre, text=titulo, padding=8)
        caja.pack(fill="x", pady=4)
        ttk.Label(caja, text=texto, wraplength=420, justify="left").pack(anchor="w")

    @staticmethod
    def _tabla(padre: tk.Misc, titulo: str, valores: dict) -> None:
        caja = ttk.LabelFrame(padre, text=titulo, padding=8)
        caja.pack(fill="x", pady=4)
        for fila, (clave, valor) in enumerate(valores.items()):
            ttk.Label(caja, text=f"{clave}:").grid(row=fila, column=0, sticky="w", padx=(0, 10))
            ttk.Label(caja, text=str(valor)).grid(row=fila, column=1, sticky="w")
