import pandas as pd
import numpy as np

COLUMNAS_REQUERIDAS = [
    "estudiante",
    "zona",
    "conectividad_mb",
    "distancia_km",
    "dispositivos_hogar",
    "estudiantes_hogar",
    "acceso_plataforma",
    "asistencia_porcentaje"
]

def cargar_datos(usar_datos_prueba=True, archivo=None):
    """
    Carga los datos desde el archivo de prueba o desde un archivo CSV subido por el usuario.
    """
    if usar_datos_prueba:
        return pd.read_csv("data/datos_acceso_educativo.csv")

    if archivo is not None:
        return pd.read_csv(archivo)

    return None


def validar_columnas(df):
    """
    Verifica que el DataFrame tenga las columnas necesarias para el análisis.
    """
    faltantes = [col for col in COLUMNAS_REQUERIDAS if col not in df.columns]
    return len(faltantes) == 0, faltantes


def procesar_datos(df):
    """
    Limpia, normaliza y calcula un índice inicial de riesgo educativo.
    """
    df = df.copy()

    df["zona"] = df["zona"].astype(str).str.strip().str.capitalize()
    df["acceso_plataforma"] = df["acceso_plataforma"].astype(str).str.strip().str.lower()

    columnas_numericas = [
        "conectividad_mb",
        "distancia_km",
        "dispositivos_hogar",
        "estudiantes_hogar",
        "asistencia_porcentaje"
    ]

    for columna in columnas_numericas:
        df[columna] = pd.to_numeric(df[columna], errors="coerce")
        df[columna] = df[columna].fillna(df[columna].median())

    df["acceso_plataforma_bin"] = df["acceso_plataforma"].map({
        "si": 1,
        "sí": 1,
        "no": 0
    }).fillna(0)

    df["relacion_dispositivos"] = df["dispositivos_hogar"] / df["estudiantes_hogar"].replace(0, np.nan)
    df["relacion_dispositivos"] = df["relacion_dispositivos"].fillna(0)

    # Índice de riesgo: entre mayor sea el valor, mayor es la dificultad de acceso.
    df["indice_riesgo"] = (
        (1 / (df["conectividad_mb"] + 1)) * 25 +
        (df["distancia_km"] / (df["distancia_km"].max() + 1)) * 25 +
        (1 / (df["relacion_dispositivos"] + 1)) * 20 +
        (1 - df["acceso_plataforma_bin"]) * 15 +
        ((100 - df["asistencia_porcentaje"]) / 100) * 15
    )

    df["indice_riesgo"] = df["indice_riesgo"].round(2)

    def clasificar(valor):
        if valor >= 45:
            return "Alto"
        elif valor >= 28:
            return "Medio"
        return "Bajo"

    df["riesgo_base"] = df["indice_riesgo"].apply(clasificar)

    return df
