import pandas as pd

# Índice: Región, Valores: Porcentaje de energía renovable
energia_renovable = pd.Series([85, 78, 65, 92, 55],
    index=['América Latina', 'Europa', 'Asia', 'África', 'América del Norte'])

# Índice: Ciudad, Valores: Residuos per cápita (kg/día)
residuos_pc = pd.Series([1.2, 1.5, 0.8, 2.1, 1.1],
    index=['Bogotá', 'Nueva York', 'Tokio', 'Dubái', 'París'])

# Índice: País, Valores: Emisiones de CO2 per cápita (toneladas)
emisiones_co2 = pd.Series([4.5, 16.2, 7.8, 1.9, 12.5],
    index=['Brasil', 'Estados Unidos', 'Alemania', 'Nigeria', 'Canadá'])

# Índice: Zona boscosa, Valores: Tasa de deforestación anual (%)
deforestacion = pd.Series([0.5, 1.2, 0.8, 2.5, 0.3],
    index=['Amazonía', 'Congo', 'Borneo', 'Siberia', 'Canadá'])

prom_renovable = int(energia_renovable.mean())

print("-------- MÉTRICAS DE DATOS INGRESADOS --------")
print(f"Porcentaje promedio de energía renovable entre cada región: {str(prom_renovable)}%")
print(f"")