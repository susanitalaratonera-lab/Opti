"""Tarea #19 - Ventana mínima: título, botón que muestra un mensaje y cuadro de texto."""

import tkinter as tk
from tkinter import messagebox, ttk


class VentanaMinima(tk.Tk):
    """Ventana de prueba para comprobar que Tkinter funciona en todos los equipos."""

    def __init__(self) -> None:
        super().__init__()
        self.title("Predicción de demanda eléctrica - Ventana mínima")
        self.geometry("420x160")

        ttk.Label(self, text="Escribe un texto:").pack(pady=(15, 5))

        self.entrada = ttk.Entry(self, width=40)
        self.entrada.pack()

        ttk.Button(self, text="Mostrar mensaje", command=self.mostrar_mensaje).pack(pady=15)

    def mostrar_mensaje(self) -> None:
        texto = self.entrada.get().strip()
        if texto:
            messagebox.showinfo("Mensaje", f"Has escrito: {texto}")
        else:
            messagebox.showwarning("Aviso", "El cuadro de texto está vacío.")


if __name__ == "__main__":
    VentanaMinima().mainloop()
