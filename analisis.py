import os

import matplotlib.pyplot as plt
import pandas as pd

home = os.path.expanduser("~")
nombre_archivo = "dos_columnas.csv"
# En Windows en español suele ser "Descargas"; en inglés, "Downloads"
for carpeta in ("Descargas", "Downloads"):
    ruta_csv = os.path.join(home, carpeta, nombre_archivo)
    if os.path.isfile(ruta_csv):
        break
else:
    raise FileNotFoundError(
        f"No se encontró {nombre_archivo} en Descargas ni en Downloads "
        f"(usuario: {home}). Coloca el CSV ahí o cambia la ruta en el script."
    )

df = pd.read_csv(ruta_csv)

print(df.head())

if {"col1", "col2"}.issubset(df.columns):
    x_col, y_col = "col1", "col2"
else:
    x_col, y_col = df.columns[0], df.columns[1]

plt.figure(figsize=(6, 5))
plt.scatter(df[x_col], df[y_col], alpha=0.85, edgecolors="black", linewidths=0.4)
plt.xlabel(x_col)
plt.ylabel(y_col)
plt.title(f"{x_col} vs. {y_col}")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()