"""Ventana de información del modelo: descripción, método,
hiperparámetros y métrica."""

import tkinter as tk
from tkinter import ttk


class VentanaInfo(tk.Toplevel):
    """Muestra el diccionario de describir_modelo() y las métricas de test."""

    def __init__(self, padre: tk.Misc, info: dict, metricas: dict) -> None:
        super().__init__(padre)
        self.title("Información del modelo")
        self.resizable(False, False)
        self.transient(padre)
        # Se abre a la derecha de la ventana principal para no taparla
        self.geometry(f"+{padre.winfo_rootx() + padre.winfo_width() + 10}+{padre.winfo_rooty()}")

        marco = ttk.Frame(self, padding=15)
        marco.pack(fill="both", expand=True)

        self._texto(marco, "Descripción", info.get("descripcion", "-"))
        self._texto(marco, "Método", info.get("metodo", "-"))
        self._tabla(marco, "Hiperparámetros", info.get("hiperparametros", {}))
        self._tabla(marco, "Métricas (conjunto de test)", metricas)

        ttk.Button(marco, text="Cerrar", command=self.destroy).pack(pady=(10, 0))

    @staticmethod
    def _texto(padre: tk.Misc, titulo: str, texto: str) -> None:
        caja = ttk.LabelFrame(padre, text=titulo, padding=8)
        caja.pack(fill="x", pady=4)
        ttk.Label(caja, text=texto, wraplength=420, justify="left").pack(anchor="w")

    @staticmethod
    def _tabla(padre: tk.Misc, titulo: str, valores: dict) -> None:
        caja = ttk.LabelFrame(padre, text=titulo, padding=8)
        caja.pack(fill="x", pady=4)
        if not valores:
            ttk.Label(caja, text="-").grid(row=0, column=0, sticky="w")
        for fila, (clave, valor) in enumerate(valores.items()):
            if isinstance(valor, float):
                valor = f"{valor:,.4f}"
            ttk.Label(caja, text=f"{clave}:").grid(row=fila, column=0, sticky="w", padx=(0, 10))
            ttk.Label(caja, text=str(valor)).grid(row=fila, column=1, sticky="w")
