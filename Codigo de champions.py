import matplotlib.pyplot as plt
import numpy as np

archivo_entrada = "equiposChampions.csv"


equipos = np.genfromtxt(
    archivo_entrada,
    delimiter=",",
    skip_header=1,
    usecols=0,
    dtype=str,
)
paises = np.genfromtxt(
    archivo_entrada,
    delimiter=",",
    skip_header=1,
    usecols=1,
    dtype=str,
)
datos_num = np.genfromtxt(
    archivo_entrada,
    delimiter=",",
    skip_header=1,
    usecols=(2, 3, 4, 5, 6),
    dtype=int,
)

ganados = datos_num[:, 0]
empatados = datos_num[:, 1]
perdidos = datos_num[:, 2]
goles_favor = datos_num[:, 3]
goles_contra = datos_num[:, 4]


puntos = ganados * 3 + empatados * 1 + perdidos * 0


diferencia_goles = goles_favor - goles_contra


encabezado = "equipo,pais,puntos,diferencia_goles"
salida = np.column_stack((equipos, paises, puntos, diferencia_goles))
np.savetxt(
    "tabla_posiciones.csv",
    salida,
    delimiter=",",
    header=encabezado,
    comments="",
    fmt="%s",
)


plt.figure(figsize=(12, 6))
plt.bar(equipos, puntos)
plt.title("Puntos por equipo")
plt.xlabel("Equipo")
plt.ylabel("Puntos")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("puntos_por_equipo.png")
plt.show()