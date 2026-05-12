import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score


def entrenar_modelo(df):
    """
    Entrena un modelo básico de árbol de decisión para clasificar el riesgo de acceso educativo.
    """
    variables = [
        "conectividad_mb",
        "distancia_km",
        "dispositivos_hogar",
        "estudiantes_hogar",
        "acceso_plataforma_bin",
        "asistencia_porcentaje",
        "relacion_dispositivos"
    ]

    X = df[variables]
    y = df["riesgo_base"]

    if len(df) < 6 or y.nunique() < 2:
        modelo = DecisionTreeClassifier(max_depth=3, random_state=42)
        modelo.fit(X, y)
        return modelo, 1.0, variables

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.25,
        random_state=42,
        stratify=y if y.value_counts().min() > 1 else None
    )

    modelo = DecisionTreeClassifier(max_depth=3, random_state=42)
    modelo.fit(X_train, y_train)

    predicciones = modelo.predict(X_test)
    precision = accuracy_score(y_test, predicciones)

    return modelo, precision, variables


def predecir_riesgo(df, modelo, variables):
    """
    Genera la clasificación de riesgo usando el modelo entrenado.
    """
    df = df.copy()
    df["riesgo_acceso"] = modelo.predict(df[variables])
    return df


def obtener_importancia_variables(modelo, variables):
    """
    Retorna la importancia de las variables usadas por el modelo.
    """
    importancia = pd.DataFrame({
        "Variable": variables,
        "Importancia": modelo.feature_importances_
    })

    importancia["Importancia"] = importancia["Importancia"].round(4)
    importancia = importancia.sort_values(by="Importancia", ascending=False)

    return importancia
