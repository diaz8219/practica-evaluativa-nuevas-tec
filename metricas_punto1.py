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


# Calcular métricas
prom_renovable = int(energia_renovable.mean())

max_residuos_cap = residuos_pc.max()
min_residuos_cap = residuos_pc.min()

prom_emisiones = emisiones_co2.mean()
estandar_emisiones = emisiones_co2.std()

sum_deforestacion = deforestacion.sum()

# Mostrar métricas al usuario
print("-------- MÉTRICAS GENERALES DE DATOS INGRESADOS --------")
print(f"Porcentaje promedio de energía renovable: ...... {prom_renovable}%\n")
print(f"Valor máximo de residuos per cápita: ........... {max_residuos_cap}")
print(f"Valor minimo de residuos per cápita: ........... {min_residuos_cap}\n")
print(f"Valor promedio de emisiones de CO2:  ........... {prom_emisiones}")
print(f"Desviación estandar de emisiones de CO2: ....... {estandar_emisiones:.2f}\n")

print("--------------------------------------------------------\n")

# Calcular métricas usando filtrado booleano

porc_superior_80 = energia_renovable[energia_renovable > 80]
ciudad_min_residuos = residuos_pc[residuos_pc == residuos_pc.min()]
paises_emisiones_menos_10 = emisiones_co2[emisiones_co2 < 10]
zonas_tasa_defor_superior_1 = deforestacion[deforestacion > 1]

print("-------- MÉTRICAS FILTRADAS DE DATOS INGRESADOS --------")
print(f"Regiones con un porcentaje de energía renovable mayor al 80%: \n{porc_superior_80}\n")
print(f"Ciudad con la menor generación de residuos per capita: \n{ciudad_min_residuos}\n")
print(f"Países con una taza de emisiones per cápita inferiores al 10 toneladas: \n{paises_emisiones_menos_10}\n")
print(f"Zonas boscosas con una taza de deforestación anual superior al 1%: \n{zonas_tasa_defor_superior_1}\n")