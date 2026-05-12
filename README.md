# Sistema basado en Inteligencia Artificial para el mejoramiento del acceso a los servicios educativos en El Cocuy, Boyacá

## Descripción del proyecto

Este repositorio contiene el prototipo funcional del proyecto de grado titulado:

**Sistema basado en inteligencia artificial para el mejoramiento del acceso a los servicios educativos en el municipio de El Cocuy, Boyacá.**

El sistema permite cargar o utilizar datos de prueba relacionados con conectividad, distancia geográfica, disponibilidad de dispositivos, acceso a plataformas educativas y asistencia escolar. A partir de estos datos, el prototipo realiza un análisis básico mediante técnicas de inteligencia artificial y genera una clasificación de riesgo de acceso educativo.

## Objetivo general

Diseñar un sistema basado en inteligencia artificial que contribuya al análisis y mejoramiento del acceso a servicios educativos en el municipio de El Cocuy, Boyacá.

## Alcance del prototipo

Este prototipo corresponde a una validación funcional en entorno controlado, orientada a evidenciar un nivel de maduración tecnológica **TRL5**. No representa una implementación definitiva en producción, sino una versión funcional para demostrar la integración de módulos principales.

## Metodología de desarrollo

El proyecto se desarrolla bajo la metodología **CDIO**:

- **Concebir:** identificación de la problemática del acceso educativo en El Cocuy, Boyacá.
- **Diseñar:** definición de arquitectura, módulos, requerimientos y flujo del sistema.
- **Implementar:** construcción del prototipo funcional con Python y Streamlit.
- **Operar:** validación del prototipo en un entorno simulado o controlado.

## Módulos del prototipo

1. **Carga de datos:** permite usar un archivo CSV o datos de prueba incluidos en el repositorio.
2. **Procesamiento:** limpia y organiza la información educativa.
3. **Análisis inteligente:** calcula un índice de riesgo y entrena un modelo básico de clasificación.
4. **Visualización:** muestra tablas, métricas y gráficos.
5. **Reporte:** permite descargar los resultados procesados en formato CSV.

## Tecnologías utilizadas

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- GitHub

## Estructura del repositorio

```text
sistema_ia_acceso_educativo_el_cocuy/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── datos_acceso_educativo.csv
│
├── src/
│   ├── procesamiento.py
│   ├── modelo.py
│   └── reportes.py
│
└── docs/
    ├── INFORME_TECNICO_FASE4.md
    └── INSTRUCCIONES_GITHUB.md
```

## Instalación local

1. Clonar el repositorio:

```bash
git clone https://github.com/TU-USUARIO/sistema-ia-acceso-educativo-el-cocuy.git
```

2. Entrar a la carpeta del proyecto:

```bash
cd sistema-ia-acceso-educativo-el-cocuy
```

3. Crear entorno virtual:

```bash
python -m venv venv
```

4. Activar entorno virtual:

En Windows:

```bash
venv\Scripts\activate
```

En Mac o Linux:

```bash
source venv/bin/activate
```

5. Instalar dependencias:

```bash
pip install -r requirements.txt
```

6. Ejecutar el prototipo:

```bash
streamlit run app.py
```

## Uso del sistema

Al ejecutar el prototipo se abrirá una interfaz web local. El usuario podrá:

- Cargar un archivo CSV con datos educativos.
- Usar los datos de prueba incluidos.
- Visualizar indicadores generales.
- Ejecutar el análisis de riesgo de acceso educativo.
- Consultar resultados por estudiante o zona.
- Descargar el reporte procesado.

## Formato esperado del archivo CSV

El archivo debe contener las siguientes columnas:

```text
estudiante,zona,conectividad_mb,distancia_km,dispositivos_hogar,estudiantes_hogar,acceso_plataforma,asistencia_porcentaje
```

## Evidencia para el documento maestro

En el documento maestro de la Fase 4 se debe anexar:

**Repositorio GitHub:**  
Agregar aquí el enlace del repositorio.

**Video de funcionamiento:**  
Agregar aquí el enlace del video de máximo 10 minutos.

## Estado del proyecto

Prototipo funcional para validación académica en entorno controlado.
