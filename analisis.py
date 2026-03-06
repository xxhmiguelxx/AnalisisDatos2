import pandas as pd

# Cargar datos
datos = pd.read_csv("datos_rendimiento_universidad.csv")

# LIMPIEZA
datos.columns = datos.columns.str.strip()
datos = datos.drop_duplicates()
datos = datos.dropna()

# CALCULOS

# Promedio general
promedio_general = round(datos["calificacion"].mean(),2)

# Reprobación por materia
reprobacion = datos.groupby("materia").apply(
    lambda x: (x["calificacion"] < 7).mean()*100
).sort_values(ascending=False)

# Promedio por carrera
promedio_carrera = datos.groupby("carrera")["calificacion"].mean().sort_values(ascending=False)

# Promedio por semestre
promedio_semestre = datos.groupby("semestre")["calificacion"].mean().sort_index()

# Estudiantes en riesgo
promedio_estudiante = datos.groupby("id_estudiante")["calificacion"].mean()
riesgo = promedio_estudiante[promedio_estudiante < 6]

# CREAR TABLAS HTML

tabla_carreras = ""
for carrera, promedio in promedio_carrera.items():
    tabla_carreras += f"""
    <tr>
        <td class="px-6 py-3">{carrera}</td>
        <td class="px-6 py-3">{round(promedio,2)}</td>
    </tr>
    """

tabla_semestres = ""
for semestre, promedio in promedio_semestre.items():
    tabla_semestres += f"""
    <tr>
        <td class="px-6 py-3">{semestre}</td>
        <td class="px-6 py-3">{round(promedio,2)}</td>
    </tr>
    """

tabla_riesgo = ""
for estudiante, promedio in riesgo.items():
    tabla_riesgo += f"""
    <tr>
        <td class="px-6 py-3">{estudiante}</td>
        <td class="px-6 py-3 text-red-600 font-bold">{round(promedio,2)}</td>
    </tr>
    """

tabla_reprobacion = ""
for materia, valor in reprobacion.items():
    tabla_reprobacion += f"""
    <tr>
        <td class="px-6 py-3">{materia}</td>
        <td class="px-6 py-3">{round(valor,2)}%</td>
    </tr>
    """

# CARGAR HTML

with open("dashboard.html","r",encoding="utf-8") as archivo:
    html = archivo.read()

# REEMPLAZAR MARCADORES

html = html.replace("{{PROMEDIO_GENERAL}}", str(promedio_general))
html = html.replace("{{TABLA_CARRERAS}}", tabla_carreras)
html = html.replace("{{TABLA_SEMESTRES}}", tabla_semestres)
html = html.replace("{{TABLA_RIESGO}}", tabla_riesgo)
html = html.replace("{{TABLA_REPROBACION}}", tabla_reprobacion)

# CREAR REPORTE FINAL

with open("reporte.html","w",encoding="utf-8") as archivo:
    archivo.write(html)

print("Reporte generado: reporte.html")