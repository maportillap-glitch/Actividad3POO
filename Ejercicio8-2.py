import tkinter as tk
from tkinter import messagebox
import math

NUM_NOTAS = 5


class Notas:
    """Guarda las notas y realiza los cálculos."""

    def __init__(self, lista_notas):
        self._lista_notas = list(lista_notas)

    def calcular_promedio(self):
        return sum(self._lista_notas) / len(self._lista_notas)

    def calcular_desviacion_estandar(self):
        promedio = self.calcular_promedio()
        varianza = sum((n - promedio) ** 2 for n in self._lista_notas) / len(self._lista_notas)
        return math.sqrt(varianza)

    def calcular_mayor(self):
        return max(self._lista_notas)

    def calcular_menor(self):
        return min(self._lista_notas)


class VentanaNotas:
    """Interfaz gráfica: pide las notas y muestra los resultados."""

    def __init__(self, root):
        self.entradas_notas = []
        self.lbl_promedio = None
        self.lbl_desviacion = None
        self.lbl_mayor = None
        self.lbl_menor = None
        self._crear_componentes(root)

    def _crear_componentes(self, root):
        root.title("Notas del estudiante")
        root.resizable(False, False)

        tk.Label(
            root,
            text="Ingrese las cinco notas obtenidas por el estudiante",
            font=("Arial", 11, "bold"),
        ).grid(row=0, column=0, columnspan=2, padx=15, pady=(15, 10))

        for i in range(NUM_NOTAS):
            tk.Label(root, text=f"Nota {i + 1}:").grid(
                row=i + 1, column=0, sticky="e", padx=(15, 5), pady=3
            )
            entrada = tk.Entry(root, width=12, justify="center")
            entrada.grid(row=i + 1, column=1, sticky="w", padx=(5, 15), pady=3)
            self.entradas_notas.append(entrada)

        marco = tk.Frame(root)
        marco.grid(row=NUM_NOTAS + 1, column=0, columnspan=2, pady=12)
        tk.Button(marco, text="Calcular", width=10, command=self._calcular).pack(side="left", padx=5)
        tk.Button(marco, text="Limpiar", width=10, command=self._limpiar).pack(side="left", padx=5)

        resultados = tk.LabelFrame(root, text="Resultados", padx=10, pady=8)
        resultados.grid(row=NUM_NOTAS + 2, column=0, columnspan=2, padx=15, pady=(0, 15), sticky="we")

        def fila(texto, numero):
            tk.Label(resultados, text=texto).grid(row=numero, column=0, sticky="w", pady=2)
            lbl = tk.Label(resultados, text="-", width=12, anchor="e", relief="sunken")
            lbl.grid(row=numero, column=1, padx=(10, 0), pady=2)
            return lbl

        self.lbl_promedio = fila("Promedio:", 0)
        self.lbl_desviacion = fila("Desviación estándar:", 1)
        self.lbl_mayor = fila("Mayor nota:", 2)
        self.lbl_menor = fila("Menor nota:", 3)

        self.entradas_notas[0].focus()

    def _calcular(self):
        lista = []
        for i, entrada in enumerate(self.entradas_notas, start=1):
            texto = entrada.get().strip().replace(",", ".")

            if texto == "":
                messagebox.showwarning("Nota faltante", f"La nota {i} no ha sido ingresada.")
                entrada.focus()
                return

            try:
                lista.append(float(texto))
            except ValueError:
                messagebox.showerror(
                    "Dato no válido", f"El valor ingresado en la nota {i} no es numérico."
                )
                entrada.focus()
                entrada.selection_range(0, tk.END)
                return

        notas = Notas(lista)
        self.lbl_promedio.config(text=f"{notas.calcular_promedio():.2f}")
        self.lbl_desviacion.config(text=f"{notas.calcular_desviacion_estandar():.2f}")
        self.lbl_mayor.config(text=f"{notas.calcular_mayor():.2f}")
        self.lbl_menor.config(text=f"{notas.calcular_menor():.2f}")

    def _limpiar(self):
        for entrada in self.entradas_notas:
            entrada.delete(0, tk.END)
        for lbl in (self.lbl_promedio, self.lbl_desviacion, self.lbl_mayor, self.lbl_menor):
            lbl.config(text="-")
        self.entradas_notas[0].focus()


if __name__ == "__main__":
    root = tk.Tk()
    VentanaNotas(root)
    root.mainloop()