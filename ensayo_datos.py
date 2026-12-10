import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt


# Título de la aplicación
st.title("Limpieza de datos")

st.write(
    "Esta aplicación permite limpiar y analizar datos "
    "de un archivo CSV."
)

# Ruta del archivo CSV
ruta = "https://raw.githubusercontent.com/shirleymena95252-hue/dayana-parcial-2/refs/heads/main/dataset.csv"

# Leer archivo CSV
df = pd.read_csv(ruta)

# 1. Mostrar los datos originales
st.header("Datos originales")
st.dataframe(df.head())

# 2. Información general
st.header("Información general")

st.write("Cantidad de filas:", df.shape[0])
st.write("Cantidad de columnas:", df.shape[1])

st.subheader("Tipos de datos")
st.write(df.dtypes)

# 3. Identificar valores nulos
st.header("Valores nulos")

st.write(df.isnull().sum())

# 4. Identificar datos duplicados
st.header("Datos duplicados")

duplicados = df.duplicated().sum()

st.write("Cantidad de datos duplicados:", duplicados)

# 5. Limpiar los datos
st.header("Proceso de limpieza")

df = df.drop_duplicates()
df = df.dropna()

st.success("Los datos han sido limpiados correctamente.")

# 6. Mostrar los datos limpios
st.header("Datos limpios")

st.dataframe(df)

# 7. Estadísticas descriptivas
st.header("Estadísticas descriptivas")

st.write(df.describe())

# 8. Visualización de datos
st.header("Gráficos")

columnas_numericas = df.select_dtypes(
    include="number"
).columns

if len(columnas_numericas) > 0:

    columna = st.selectbox(
        "Selecciona una columna para visualizar:",
        columnas_numericas
    )

    st.bar_chart(df[columna])

else:
    st.warning("No hay columnas numéricas para graficar.")

# 9. Descargar archivo limpio
st.header("Descargar datos limpios")

csv = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Descargar archivo CSV limpio",
    data=csv,
    file_name="datos_limpios.csv",
    mime="text/csv"
)

st.success("Aplicación finalizada.")