import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------------------------------------
# 1. Leer el archivo peliculas.csv
# ---------------------------------------------------------
peliculas = pd.read_csv("peliculas.csv")

# ---------------------------------------------------------
# 2. Extraer y transformar datos
# ---------------------------------------------------------
# Nuevo DataFrame solo con titulo, genero y calificacion
df = peliculas[["titulo", "genero", "calificacion"]].copy()

# Columna "clásica": Sí si fue estrenada antes de 1995
# (el año se toma del DataFrame original)
df["clásica"] = peliculas["anio"].apply(lambda anio: "Sí" if anio < 1995 else "No")


# Columna "Apreciación" según la calificación.
# Los rangos del enunciado comparten extremos (7.0, 5.0, 3.0), asi que
# el extremo inferior de cada rango queda incluido en ese rango:
#   Excelente: calificacion > 8.5
#   Buena:     7.0 <= calificacion <= 8.5
#   Regular:   5.0 <= calificacion < 7.0
#   Mala:      3.0 <= calificacion < 5.0
#   Pésima:    0.0 <= calificacion < 3.0
def clasificar(calificacion):
    if calificacion > 8.5:
        return "Excelente"
    elif calificacion >= 7.0:
        return "Buena"
    elif calificacion >= 5.0:
        return "Regular"
    elif calificacion >= 3.0:
        return "Mala"
    else:
        return "Pésima"


df["Apreciación"] = df["calificacion"].apply(clasificar)

# Exportar el resultado a un archivo .csv
# (utf-8-sig para que Excel muestre bien las tildes)
df.to_csv("peliculas_transformadas.csv", index=False, encoding="utf-8-sig")

# ---------------------------------------------------------
# 3. Analizar datos
# ---------------------------------------------------------
# Promedio de calificacion por genero
promedio_por_genero = df.groupby("genero")["calificacion"].mean().sort_values(ascending=False)

plt.figure(figsize=(11, 6))
plt.bar(promedio_por_genero.index, promedio_por_genero.values)
plt.title("Promedio de calificación por género")
plt.xlabel("Género")
plt.ylabel("Calificación promedio")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("generosCalificaciones.png")
plt.close()

# Cantidad de peliculas por genero
cantidad_por_genero = df["genero"].value_counts()

plt.figure(figsize=(11, 6))
plt.bar(cantidad_por_genero.index, cantidad_por_genero.values)
plt.title("Cantidad de películas por género")
plt.xlabel("Género")
plt.ylabel("Cantidad de películas")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("generosCantidad.png")
plt.close()

print(df.head(10))
print()
print(promedio_por_genero.round(2))
print()
print(cantidad_por_genero)
