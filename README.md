# Proyecto de Análisis de Delitos Sexuales en Colombia

## Descripción

Este proyecto realiza un análisis exploratorio de datos (EDA) sobre los delitos sexuales en Colombia utilizando el dataset `DELITOS_SEXUALES.csv`. El análisis incluye estadísticas descriptivas, tendencias temporales, análisis por regiones y municipios, y visualizaciones para identificar patrones y anomalías.

## Dataset

- **Archivo**: `DELITOS_SEXUALES.csv`
- **Número de registros**: 275,083
- **Columnas**:
  - FECHA HECHO: Fecha del delito
  - COD_DEPTO: Código del departamento
  - DEPARTAMENTO: Nombre del departamento
  - COD_MUNI: Código del municipio
  - MUNICIPIO: Nombre del municipio
  - ZONA: Zona (urbana/rural)
  - SEXO: Género de la víctima
  - CANTIDAD: Número de delitos reportados

## Análisis Realizado

1. **Carga y resumen de datos**: Información sobre columnas, tipos de datos y primeras filas.
2. **Valores nulos**: Identificación de datos faltantes (principalmente en SEXO).
3. **Estadísticas descriptivas**: Resumen numérico de la columna CANTIDAD.
4. **Análisis por regiones**: Departamentos con mayor y menor cantidad de delitos.
5. **Tendencias temporales**: Evolución de delitos por año.
6. **Detección de anomalías**: Outliers en la cantidad de delitos.
7. **Visualizaciones**: Gráficos de barras y líneas para ilustrar los hallazgos.
8. **Análisis detallado**: Enfoque en el departamento de Bolívar y el municipio de El Carmen de Bolívar, incluyendo tendencias por sexo.

## Archivos del Proyecto

- `analisis_completo.ipynb`: Notebook de Jupyter con el análisis detallado paso a paso.
- `analisis_script.py`: Script de Python que realiza el mismo análisis de manera programática.
- `DELITOS_SEXUALES.csv`: Dataset utilizado para el análisis.
- `README.md`: Este archivo.

## Requisitos

- Python 3.x
- Librerías: pandas, matplotlib, seaborn
- Jupyter Notebook (para ejecutar el .ipynb)

## Conclusiones Principales

- La región con mayor cantidad de delitos es Bogotá D.C. con 75,392 casos.
- La región con menor cantidad es Vaupés con 377 casos.
- Tendencia por año: Aumento desde 2003 hasta pico en 2019 (38,205 casos), con disminución reciente.
- Se encontraron 54,197 datos atípicos en la cantidad de delitos.
- La mayoría de los delitos ocurren en zonas urbanas y afectan principalmente a mujeres.
- En Bolívar, Cartagena lidera, y El Carmen de Bolívar muestra patrones similares.

## Cómo Ejecutar

1. Asegúrate de tener las librerías instaladas: `pip install pandas matplotlib seaborn`
2. Para el notebook: Abre `analisis_completo.ipynb` en Jupyter y ejecuta las celdas.
3. Para el script: Ejecuta `python analisis_script.py` en la terminal.

Los gráficos se guardan como `bar_chart.png` y `line_chart.png` en el script.
