import tkinter as tk
from tkinter import ttk, messagebox
import math
from abc import ABC, abstractmethod


class FiguraGeometrica(ABC):

    def __init__(self, nombre, imagen):
        self._nombre = nombre
        self._imagen = imagen

    def obtener_nombre(self):
        return self._nombre

    def obtener_imagen(self):
        return self._imagen

    @abstractmethod
    def calcular_volumen(self):
        pass

    @abstractmethod
    def calcular_superficie(self):
        pass


class Cilindro(FiguraGeometrica):
    def __init__(self, radio, altura):
        super().__init__("Cilindro", "cilindro")
        self._radio = radio
        self._altura = altura

    def calcular_volumen(self):
        return math.pi * self._radio ** 2 * self._altura

    def calcular_superficie(self):
        return 2 * math.pi * self._radio * (self._radio + self._altura)


class Esfera(FiguraGeometrica):
    def __init__(self, radio):
        super().__init__("Esfera", "esfera")
        self._radio = radio

    def calcular_volumen(self):
        return 4 / 3 * math.pi * self._radio ** 3

    def calcular_superficie(self):
        return 4 * math.pi * self._radio ** 2


class Piramide(FiguraGeometrica):

    def __init__(self, base, altura, apotema):
        super().__init__("Pirámide", "piramide")
        self._base = base
        self._altura = altura
        self._apotema = apotema

    def calcular_volumen(self):
        return self._base ** 2 * self._altura / 3

    def calcular_superficie(self):
        return self._base ** 2 + 2 * self._base * self._apotema


class Cubo(FiguraGeometrica):
    def __init__(self, lado):
        super().__init__("Cubo", "cubo")
        self._lado = lado

    def calcular_volumen(self):
        return self._lado ** 3

    def calcular_superficie(self):
        return 6 * self._lado ** 2


class Prisma(FiguraGeometrica):

    def __init__(self, largo, ancho, altura):
        super().__init__("Prisma", "prisma")
        self._largo = largo
        self._ancho = ancho
        self._altura = altura

    def calcular_volumen(self):
        return self._largo * self._ancho * self._altura

    def calcular_superficie(self):
        return 2 * (self._largo * self._ancho
                    + self._largo * self._altura
                    + self._ancho * self._altura)


FIGURAS = {
    "Cilindro": (Cilindro, [("Radio (cm):", "radio"), ("Altura (cm):", "altura")]),
    "Esfera": (Esfera, [("Radio (cm):", "radio")]),
    "Pirámide": (Piramide, [("Base (cm):", "base"), ("Altura (cm):", "altura"),
                            ("Apotema (cm):", "apotema")]),
    "Cubo": (Cubo, [("Lado (cm):", "lado")]),
    "Prisma": (Prisma, [("Largo (cm):", "largo"), ("Ancho (cm):", "ancho"),
                        ("Altura (cm):", "altura")]),
}


class VentanaFiguras:
    def __init__(self, root):
        self.combo_figura = None
        self.entradas = {}
        self.lbl_imagen = None
        self.lbl_volumen = None
        self.lbl_superficie = None
        self._marco_datos = None
        self._foto = None
        self._crear_componentes(root)

    def _crear_componentes(self, root):
        root.title("Figuras geométricas")
        root.resizable(False, False)

        superior = tk.Frame(root)
        superior.grid(row=0, column=0, padx=15, pady=(15, 5), sticky="w")
        tk.Label(superior, text="Figura:", font=("Arial", 11, "bold")).pack(side="left")
        self.combo_figura = ttk.Combobox(
            superior, values=list(FIGURAS), state="readonly", width=14
        )
        self.combo_figura.pack(side="left", padx=8)
        self.combo_figura.bind("<<ComboboxSelected>>", self._cambiar_figura)

        centro = tk.Frame(root)
        centro.grid(row=1, column=0, padx=15, pady=5)
        self.lbl_imagen = tk.Label(centro, width=160, height=160, relief="groove")
        self.lbl_imagen.pack(side="left", padx=(0, 15))
        self._marco_datos = tk.Frame(centro)
        self._marco_datos.pack(side="left")

        tk.Button(root, text="Calcular", width=14, command=self._calcular).grid(
            row=2, column=0, pady=8
        )

        resultados = tk.LabelFrame(root, text="Resultados", padx=10, pady=8)
        resultados.grid(row=3, column=0, padx=15, pady=(0, 15), sticky="we")
        tk.Label(resultados, text="Volumen:").grid(row=0, column=0, sticky="w", pady=2)
        self.lbl_volumen = tk.Label(resultados, text="-", width=18, anchor="e", relief="sunken")
        self.lbl_volumen.grid(row=0, column=1, padx=(10, 0), pady=2)
        tk.Label(resultados, text="Superficie:").grid(row=1, column=0, sticky="w", pady=2)
        self.lbl_superficie = tk.Label(resultados, text="-", width=18, anchor="e", relief="sunken")
        self.lbl_superficie.grid(row=1, column=1, padx=(10, 0), pady=2)

        self.combo_figura.current(0)
        self._cambiar_figura()

    def _cambiar_figura(self, evento=None):
        nombre = self.combo_figura.get()
        clase, campos = FIGURAS[nombre]

        for widget in self._marco_datos.winfo_children():
            widget.destroy()
        self.entradas = {}
        for fila, (texto, parametro) in enumerate(campos):
            tk.Label(self._marco_datos, text=texto).grid(row=fila, column=0, sticky="e", pady=4)
            entrada = tk.Entry(self._marco_datos, width=10, justify="center")
            entrada.grid(row=fila, column=1, padx=(8, 0), pady=4)
            self.entradas[parametro] = entrada
        next(iter(self.entradas.values())).focus()

        clave = {"Cilindro": "cilindro", "Esfera": "esfera", "Pirámide": "piramide",
                 "Cubo": "cubo", "Prisma": "prisma"}[nombre]
        self._foto = tk.PhotoImage(data=IMAGENES[clave])
        self.lbl_imagen.config(image=self._foto, width=160, height=160)

        self.lbl_volumen.config(text="-")
        self.lbl_superficie.config(text="-")

    def _calcular(self):
        nombre = self.combo_figura.get()
        clase, campos = FIGURAS[nombre]
        valores = {}
        for texto, parametro in campos:
            entrada = self.entradas[parametro]
            dato = entrada.get().strip().replace(",", ".")
            etiqueta = texto.replace(":", "")

            if dato == "":
                messagebox.showwarning("Dato faltante", f"No ha ingresado: {etiqueta}")
                entrada.focus()
                return
            try:
                numero = float(dato)
            except ValueError:
                messagebox.showerror("Dato no válido", f"{etiqueta} debe ser un número.")
                entrada.focus()
                entrada.selection_range(0, tk.END)
                return
            if numero <= 0:
                messagebox.showerror("Dato no válido", f"{etiqueta} debe ser mayor que cero.")
                entrada.focus()
                entrada.selection_range(0, tk.END)
                return
            valores[parametro] = numero

        figura = clase(**valores)
        self.lbl_volumen.config(text=f"{figura.calcular_volumen():.2f} cm³")
        self.lbl_superficie.config(text=f"{figura.calcular_superficie():.2f} cm²")


# Imágenes de las figuras 
IMAGENES = {
    "cilindro": (
        "iVBORw0KGgoAAAANSUhEUgAAAKAAAACgBAMAAAB54XoeAAAAMFBMVEX////u8/jG2++/1Oi0yuGeyuGXwNx0ospE"
        "frYxbqwpaaohZacgZaceYaUPVp8IUZzJuOA1AAADVElEQVR42u3YT0zTUBwH8F+7zcWLtBsKMVG2OjTRixARuImg"
        "4A3/xT8x/iVkGNFggIHi34CTOBYPmgHRqBdhGtQbgpGReJAIcdxAkW4eJNGwtnowZIM9L8Qorn19hXh639Py8t6n"
        "v7bvvXYFoKGhoaGhoaGh+X9h9PVy2jhAEUlZCtBVLOQVzf+e7hFHBhYFspWl5TDdo8gAAMAzeUWQ8HVGjYKmOg8X"
        "DMf+rMmVY69DrcFRQ2B+d1brp9A/zenbPSvq28hBpul699PUlZj2t4wXKoQg03TV80z1aNntMyqiKljt97zQuByW"
        "9lWbUlevMsD6pl7Lg2TvCWaIoELGb/Fj5ueG55mK/gqtPUdwE15inalKZFUO34ldQajzPOgHd4/iV+3cSgLw2CAe"
        "nP1JAPJ69iCeAFTK8Z4FEYCDNXgwY5YATGZuxnmma1ECEDXfwYG7ChQScHx5hba38/bllKBZba02BuCelhfwpt63"
        "WbURsarGFofqk+FgwBsGMhBiVWUv93Epd44dt5rVPNVTBoCYO7810Ta8cBGa9uaXf/WoPqfMWnve22/ZDag/LIqR"
        "+RabINgruI8336sPMmveysnJd0JeA4A0EgYAe7ETYDr4mzcAAkjSSJDnbOsqeZBjw0+QHMEMMOOXmCQBvNL9bsMu"
        "9csSBSlIQQpSkIIUpCAFKUhBClKQgksG8ry+72E6QEbgS9x8Rzvb8ZgtyWW4xf0BZ4S503GfKMqVChzgkMixHX0P"
        "0hSjIJO28bDPK4MCoAAgGUQAN2+66wsbA20FU2NnFjbKMlRnmddEDIAOy1hE5SOErTBrkPimuGomVMuQuqICKWg6"
        "d0XjaqCotYgMZJKXFM37Pz7DEYEFadoeoKHvJCB7SMFNeGR1kIB+/CKLk4DJKB5MsgQgp2cf+EGwCUX0dJojqPDh"
        "cby3LE5Q4erP+D5rHxGA5oQDu5OGtpHs5EencD3OfiF7NISatTuU4c/h72TImmJZsgaAVOxVrYG9SO4BZDxP1Kac"
        "4ExpKG7AA2AvoMSNnIWtdncIdTnAWNY3IvTBe8o5Xyhj29pwH6HASa0HG4a0V6TXAsDEgAKMaw8A9IX6w7AIEABs"
        "W3IYXsiFSVFWYq8jQENDQ0NDQ0NDYzi/AA3z+yQImF3rAAAAAElFTkSuQmCC"
    ),
    "esfera": (
        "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"
    ),
    "piramide": (
        "iVBORw0KGgoAAAANSUhEUgAAAKAAAACgBAMAAAB54XoeAAAAMFBMVEX////m7fWeyuGcx9+YwtyQtdR/r9FrrtZ3"
        "rdF5psxipM9Oi74yc7AaYKQMVJ4IUZxZ4DO4AAAEeUlEQVR42u2ZTWwbRRTH/zux03hr0Aq3qtTWxYpRK5U4ceUT"
        "SFWAEOglKKRC4tYCVW5EkeAAtLQNEhI9FDlwKCe8wIlLVHoD1bE5IFHE1oGmB0v5wmpLiCpn+BDFsXeXg9e7trOz"
        "9mb3gND85cO8N84vb96+mXmbAFxcXFxcXFxcXFz/CQmv+AwMq119jXQNjBPZ3wgLm3/6yiNqQZX8XLKoyaWrfkY4"
        "dGfwfsVP4M2Jga3VmH9LJkNrOil85R9QpLQiKEf9A8bL0EoDi6d9A2ZCAJXmZvwCksQ8IEtqWPIJKG5cBHIx9WfZ"
        "J2B8XQK0CLKjPgEzGgV0Au03yRdgT+IAgIoAdeGqL8BQeQmAVkpCedIX4MiNaQCgEmp3k34AL3xNAUCWgMJnPgAD"
        "iRcBALkYoDzuAzBUjAIAtAhQu5X2DnzmzhYAQCcA5l71Dvzwcg6o1w2gViWvwOChcn2ZWikJdNh+3QD7im8bIyoB"
        "yD7nFTixcsgYyRKA6rrkEXj+4/3GKBcDgIVvvQGD0bsrxlCLAIDjTUC6SeE/08ZQJwBQWxz3BJwonKDGsCIAAFZm"
        "vQCF82mzkdNKSQBQdnsBBqN/7DcNKgGAekv2ANxX7F02DbleMfMnPQAnCrW8adTrBuoWsxSFjilcegnUuv1uvgsA"
        "OCE8tdMI+6L0kmXpxvezT+x4yXuLQtSyjLpB9V5sp8CZQm/Vsoy6AZiNWKBTCl8YJatNNjWehjK2wwj7HqIPLjbZ"
        "Rt2gxmrESMcU4k3aZOcauWM1Yp2AMzk822zXzxsArEaMdEphOiA2Oxp1w7wJOgD7wgiuNDsq5k5gNGIdgHtvQGuJ"
        "xKwbViPWATi7gFC+xdOoG1Yj5gwUjqfxSatLNuOyb8ScgaEwyIFWl1k3jEbMGbjnB+xabnWZdcNoxJyBs3kIa60u"
        "3foJ20bMESiMyXjQ1mxZdWPfiDkCxRrwHm1bcsnKnF0jRjqkkDzd7qRW+dk1Yo5AWUbv/W3OJqDN9nO6U4TqYYgf"
        "pDWC8iPWZ+N6XklBSUFJqbffEd28c+/+u7//aE6/ltOvFfTPV/WPNvUzuj6ma2d19ayuntNr5zRXET76xenAp9NS"
        "W4S//jRnRtg7+rCbK0CWcaRcLgMAtT5EUKCg/nl5yk2EQvWw8OUk3ebPfr/Q6FIuBN08ZXELwvp2XlPdjHznqg73"
        "/IhTU3aZaAADg+OugLK86zU7v3nepP6iboDkeH70ut1E47zpOTbs6qIPVYTXn7ebaJw3ZN+aq9PmMUV/y3aicd6c"
        "/MbdiZ1JXynYThjnTSAx7gpIEsWDjKl63YzcdneNihtvXGY9fglAT3LYHTCuHMwzpnIxAKkAddfOZa5kWVNaBED/"
        "lLtmiSQmmY9LJ0BwQHYHFH8PMYEVwX4bOy45/sv7TKBWSi4Oxl12sJlLC+xdTiXbbewEJENLTidv5Niwyxef8OYR"
        "B2B4XmReTowcppYnnd4nI138dbcthbqjHP7PwFhycNzx96lz4OLi4uLi4uLi4uLi4uL6H+tfBEqIrEbrDcIAAAAA"
        "SUVORK5CYII="
    ),
    "cubo": (
        "iVBORw0KGgoAAAANSUhEUgAAAKAAAACgBAMAAAB54XoeAAAAMFBMVEX////g6fLG2+/E1+qeyuGivtuQtNePs9dr"
        "rtZqo85CiL4zca8hZacXXaIRWJ8IUZzVFi5wAAABhElEQVR42u3YsS4EURjF8WuWYiIRhUIpbCU6ki0pdRRKr6Hy"
        "Ap5gEpUohagl3oCotMIodCST1Qr6dc/35Tt3aJx/ObP37G93i91sSkoppZRSSv3rpvyHzOwax2/a+HOefBk9x4X1"
        "+LBD9wbN+9zEpWl3sLm6gPfWPuPvYT0eQWB1e709Kax8INxLq7M/PxLvJdf7I3ivOr3MXOwZ6AnDQE8YBjrCONAR"
        "xoG2kADaQgJoChmgKWSAlpACWkIKaAg5oCHkgFhIArGQBEIhC4RCFoiENBAJaSAQ8kAw2DxswBOLJhAMbi0d4yNn"
        "KT7YPeITyx0x+HaAT5zbX2vuL4doGtSgBjWoQQ1qUIN/Njh8iv6J4XA21/sVDl/aXoUZYJkwAywS5oBFwhywRJgF"
        "lgizwAJhHlggzAN5IQDyQgCkhQhICxGQFUIgK4RAUoiBpBADOaEB5IQGkBJaQEpoARmhCWSECxaQEe6sxP8VGRzh"
        "E/P3bXzw9QOfuNtLSimllFJKKfWLfQMBiJF+nN7mTQAAAABJRU5ErkJggg=="
    ),
    "prisma": (
        "iVBORw0KGgoAAAANSUhEUgAAAKAAAACgBAMAAAB54XoeAAAAMFBMVEX////P3evG2++eyuGGstRrrtZwo8xPlMVD"
        "f7gxbqwhZacbX6QYXKINVZ4JUpwIUZyls29QAAABgElEQVR42u3YIU4DQRTG8dkNCIJAIEiqSEUFQSA4ACHcAE1A"
        "I3ANtyCrq0gFtyAYDlBuMKp6LYgWC9335s18bxJo8n2u6eafX0ZsdxsCx3Ecx3Ecx3Ec98drrO9fz6zEwWH/49OO"
        "cfVoNDOuaKd3XX6wmd9HI3g67X/1DeCR1Wufu5AfbOYP1gmefC4KgjnAp5AfzALGgiAATAYRYDKIAFNBCJgKQsBE"
        "EAMmghhQD4JAPQgC1SAKVIMoUAvCQC0IA5UgDlSCOFAOOoBy0AEUgx6gGPQApaALKP3Q71+srOeTy8dQEFyFsSX8"
        "iiXB9UtnCd8Tx1v7cY5BBhnc1uCxdbcpJd2c1xVOln1VYXt7VfcMJ8tY9Qw3gW7hJtArHAC9wgHQKRwCncIh0CcU"
        "gD6hAHQJJaBLKAE9QhHoEYpAh1AGOoQyEBcqQFyoAGGhBoSFGhAVqkBUqAJBoQ4EhbsqUPpTd+9jYb2nXI9LXs3W"
        "b6ZwFgPHcRzHcRzHcRzH/Z99A7NHd90dHMWKAAAAAElFTkSuQmCC"
    ),
}


if __name__ == "__main__":
    root = tk.Tk()
    VentanaFiguras(root)
    root.mainloop()