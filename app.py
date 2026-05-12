import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from src.procesamiento import cargar_datos, procesar_datos, validar_columnas
from src.modelo import entrenar_modelo, predecir_riesgo, obtener_importancia_variables
from src.reportes import convertir_df_a_csv

st.set_page_config(
    page_title="Sistema IA - Acceso Educativo El Cocuy",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Sistema IA para el análisis del acceso educativo")
st.subheader("Municipio de El Cocuy, Boyacá")

st.markdown(
    """
    Este prototipo funcional permite analizar condiciones asociadas al acceso a servicios educativos,
    tales como conectividad, distancia geográfica, disponibilidad de dispositivos y asistencia escolar.

    El sistema usa un modelo básico de clasificación para identificar el nivel de riesgo de acceso educativo.
    """
)

st.sidebar.header("Configuración")
usar_datos_prueba = st.sidebar.checkbox("Usar datos de prueba", value=True)

archivo = None
if not usar_datos_prueba:
    archivo = st.sidebar.file_uploader("Cargar archivo CSV", type=["csv"])

try:
    df = cargar_datos(usar_datos_prueba=usar_datos_prueba, archivo=archivo)

    if df is None:
        st.info("Carga un archivo CSV o activa la opción de datos de prueba.")
        st.stop()

    columnas_ok, faltantes = validar_columnas(df)

    if not columnas_ok:
        st.error("El archivo no contiene todas las columnas requeridas.")
        st.write("Columnas faltantes:", faltantes)
        st.stop()

    df_procesado = procesar_datos(df)
    modelo, precision, variables = entrenar_modelo(df_procesado)
    df_resultado = predecir_riesgo(df_procesado, modelo, variables)

    st.success("Datos cargados y procesados correctamente.")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Registros analizados", len(df_resultado))

    with col2:
        riesgo_alto = (df_resultado["riesgo_acceso"] == "Alto").sum()
        st.metric("Riesgo alto", int(riesgo_alto))

    with col3:
        promedio_conectividad = round(df_resultado["conectividad_mb"].mean(), 2)
        st.metric("Conectividad promedio", f"{promedio_conectividad} Mb")

    with col4:
        promedio_asistencia = round(df_resultado["asistencia_porcentaje"].mean(), 2)
        st.metric("Asistencia promedio", f"{promedio_asistencia}%")

    st.divider()

    tab1, tab2, tab3, tab4 = st.tabs([
        "Datos procesados",
        "Análisis de riesgo",
        "Visualizaciones",
        "Reporte"
    ])

    with tab1:
        st.write("### Tabla de datos procesados")
        st.dataframe(df_resultado, use_container_width=True)

    with tab2:
        st.write("### Clasificación de riesgo de acceso educativo")
        st.write(
            """
            El modelo clasifica el riesgo en tres niveles:

            - **Bajo:** condiciones favorables de acceso.
            - **Medio:** presencia de algunas limitaciones.
            - **Alto:** condiciones críticas de acceso educativo.
            """
        )

        conteo_riesgo = df_resultado["riesgo_acceso"].value_counts().reset_index()
        conteo_riesgo.columns = ["Nivel de riesgo", "Cantidad"]
        st.dataframe(conteo_riesgo, use_container_width=True)

        st.write(f"Precisión estimada del modelo en validación interna: **{round(precision * 100, 2)}%**")

        importancia = obtener_importancia_variables(modelo, variables)
        st.write("### Importancia de variables")
        st.dataframe(importancia, use_container_width=True)

    with tab3:
        st.write("### Distribución por nivel de riesgo")

        fig1, ax1 = plt.subplots()
        df_resultado["riesgo_acceso"].value_counts().plot(kind="bar", ax=ax1)
        ax1.set_xlabel("Nivel de riesgo")
        ax1.set_ylabel("Cantidad de registros")
        ax1.set_title("Distribución de riesgo de acceso educativo")
        st.pyplot(fig1)

        st.write("### Conectividad promedio por zona")
        fig2, ax2 = plt.subplots()
        df_resultado.groupby("zona")["conectividad_mb"].mean().plot(kind="bar", ax=ax2)
        ax2.set_xlabel("Zona")
        ax2.set_ylabel("Conectividad promedio Mb")
        ax2.set_title("Conectividad promedio por zona")
        st.pyplot(fig2)

        st.write("### Distancia promedio por zona")
        fig3, ax3 = plt.subplots()
        df_resultado.groupby("zona")["distancia_km"].mean().plot(kind="bar", ax=ax3)
        ax3.set_xlabel("Zona")
        ax3.set_ylabel("Distancia promedio Km")
        ax3.set_title("Distancia promedio hacia el servicio educativo")
        st.pyplot(fig3)

    with tab4:
        st.write("### Descargar reporte")
        st.write(
            """
            El reporte contiene los datos procesados, el índice de riesgo calculado y la clasificación
            generada por el modelo.
            """
        )

        csv = convertir_df_a_csv(df_resultado)

        st.download_button(
            label="Descargar reporte CSV",
            data=csv,
            file_name="reporte_acceso_educativo_el_cocuy.csv",
            mime="text/csv"
        )

        st.write("### Conclusión preliminar")
        st.write(
            """
            El prototipo permite identificar estudiantes o zonas con mayores dificultades de acceso
            educativo. Esta información puede apoyar la toma de decisiones para priorizar estrategias
            de conectividad, dotación tecnológica y acompañamiento académico.
            """
        )

except Exception as e:
    st.error("Ocurrió un error durante la ejecución del prototipo.")
    st.exception(e)
