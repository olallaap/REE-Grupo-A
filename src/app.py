import tkinter as tk
from tkinter import ttk, filedialog, messagebox

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from src.data import load_csv
from src.plots import plot_demanda, plot_desviaciones


class Aplicacion(tk.Tk):

    def __init__(self):
        super().__init__()

        self.title("REE - Visualizador de demanda electrica")
        self.geometry("1100x700")
        self.minsize(800, 500)

        self.datos = None
        self.canvas = None
        self.figura = None

        ttk.Label(
            self,
            text="Sistema de visualizacion de demanda electrica",
            font=("Arial", 18, "bold"),
        ).pack(pady=15)

        controles = ttk.Frame(self)
        controles.pack(pady=10)

        ttk.Button(
            controles,
            text="Cargar CSV",
            command=self.cargar_csv,
        ).pack(side="left", padx=5)

        ttk.Button(
            controles,
            text="Visualizar demanda",
            command=self.mostrar_demanda,
        ).pack(side="left", padx=5)

        ttk.Button(
            controles,
            text="Mostrar desviaciones",
            command=self.mostrar_desviaciones,
        ).pack(side="left", padx=5)

        ttk.Label(controles, text="Separador:").pack(
            side="left", padx=5
        )

        self.separador = tk.StringVar(value=",")

        ttk.Combobox(
            controles,
            textvariable=self.separador,
            values=[",", ";"],
            state="readonly",
            width=4,
        ).pack(side="left")

        self.estado = tk.StringVar(
            value="Seleccione un fichero CSV."
        )

        ttk.Label(
            self,
            textvariable=self.estado,
        ).pack(pady=10)

        self.panel = ttk.Frame(self)
        self.panel.pack(fill="both", expand=True, padx=15, pady=10)

        self.protocol("WM_DELETE_WINDOW", self.cerrar)

    def cargar_csv(self):
        ruta = filedialog.askopenfilename(
            filetypes=[("Archivos CSV", "*.csv")]
        )

        if not ruta:
            return

        try:
            datos = load_csv(ruta, sep=self.separador.get())
            fig, _ = plot_demanda(datos)

            self.datos = datos
            self.mostrar_figura(fig)

            self.estado.set(
                f"Fichero cargado: {len(self.datos)} registros."
            )

        except Exception as error:
            messagebox.showerror("Error de carga", str(error))

    def mostrar_demanda(self):
        if self.datos is None:
            messagebox.showwarning("Aviso", "Cargue primero un CSV.")
            return

        try:
            fig, _ = plot_demanda(self.datos)
            self.mostrar_figura(fig)

        except Exception as error:
            messagebox.showerror("Error", str(error))

    def mostrar_desviaciones(self):
        if self.datos is None:
            messagebox.showwarning("Aviso", "Cargue primero un CSV.")
            return

        try:
            col = "Prevista"

            if "demanda_prevista" in self.datos.columns:
                col = "demanda_prevista"

            fig, _ = plot_desviaciones(self.datos, col)
            self.mostrar_figura(fig)

        except Exception as error:
            messagebox.showerror("Error", str(error))

    def mostrar_figura(self, fig):
        if self.canvas is not None:
            self.canvas.get_tk_widget().destroy()

        if self.figura is not None:
            plt.close(self.figura)

        self.figura = fig
        self.canvas = FigureCanvasTkAgg(fig, master=self.panel)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(
            fill="both", expand=True
        )

    def cerrar(self):
        plt.close("all")
        self.destroy()


if __name__ == "__main__":
    app = Aplicacion()
    app.mainloop()