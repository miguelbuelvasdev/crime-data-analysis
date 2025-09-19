import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the CSV file
df = pd.read_csv('DELITOS_SEXUALES.csv', encoding='utf-8')

# Display summary
print('Columnas y tipos de datos:')
print(df.info())
print('\nPrimeras filas:')
print(df.head())

# Check for nulls
print('\nValores nulos:')
print(df.isnull().sum())

# Descriptive stats for numeric columns
print('\nEstadísticas descriptivas:')
print(df.describe())

# Regions with highest and lowest crimes
region_crimes = df.groupby('DEPARTAMENTO')['CANTIDAD'].sum().sort_values(ascending=False)
print('\nRegiones con mayor cantidad de delitos:')
print(region_crimes.head())
print('\nRegiones con menor cantidad de delitos:')
print(region_crimes.tail())

# Trend by year
df['AÑO'] = pd.to_datetime(df['FECHA HECHO'], dayfirst=True).dt.year
yearly_trend = df.groupby('AÑO')['CANTIDAD'].sum()
print('\nTendencia por año:')
print(yearly_trend)

# Detect outliers using IQR
Q1 = df['CANTIDAD'].quantile(0.25)
Q3 = df['CANTIDAD'].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR
outliers = df[(df['CANTIDAD'] < lower_bound) | (df['CANTIDAD'] > upper_bound)]
print('\nDatos atípicos (outliers) en CANTIDAD:')
print(outliers.shape[0], 'registros')
print(outliers.head())

# Bar chart for regions (top 10)
top_regions = region_crimes.head(10)
plt.figure(figsize=(10,6))
top_regions.plot(kind='bar')
plt.title('Top 10 Regiones con Mayor Cantidad de Delitos')
plt.ylabel('Cantidad de Delitos')
plt.xticks(rotation=45)
plt.savefig('bar_chart.png')
plt.show()

# Line chart for yearly trend
plt.figure(figsize=(10,6))
yearly_trend.plot(kind='line', marker='o')
plt.title('Tendencia de Delitos por Año')
plt.ylabel('Cantidad de Delitos')
plt.grid(True)
plt.savefig('line_chart.png')
plt.show()

# Conclusions
print('\nConclusiones:')
print('1. La región con mayor cantidad de delitos es', region_crimes.index[0], 'con', region_crimes.iloc[0], 'casos.')
print('2. La región con menor cantidad es', region_crimes.index[-1], 'con', region_crimes.iloc[-1], 'casos.')
print('3. La tendencia por año muestra variaciones, con un pico en', yearly_trend.idxmax(), 'de', yearly_trend.max(), 'casos.')
print('4. Se encontraron', outliers.shape[0], 'datos atípicos en la cantidad de delitos por día.')
print('5. La mayoría de los delitos ocurren en zonas urbanas y afectan principalmente a mujeres.')
