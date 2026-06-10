import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Configuración de la página
st.set_page_config(
    page_title="Productos",
    page_icon="📦"
)

# Título principal
st.title("📦 Catálogo de Productos")

# Imagen
st.image(
    "https://images.unsplash.com/photo-1556742049-0cfed4f6a45d",
    caption="Catálogo de Productos"
)

# DataFrame de productos
df = pd.DataFrame({
    "Nombre": [
        "Laptop",
        "Mouse",
        "Teclado",
        "Monitor",
        "Auriculares"
    ],
    "Categoría": [
        "Tecnología",
        "Accesorios",
        "Accesorios",
        "Tecnología",
        "Audio"
    ],
    "Precio": [
        3500000,
        80000,
        150000,
        900000,
        250000
    ],
    "Stock": [
        10,
        50,
        30,
        15,
        25
    ]
})

# Mostrar tabla
st.subheader("Lista de Productos")
st.dataframe(df)

# Filtro por categoría
st.subheader("Filtrar por Categoría")

categorias = st.multiselect(
    "Selecciona una o más categorías:",
    options=df["Categoría"].unique(),
    default=df["Categoría"].unique()
)

df_filtrado = df[df["Categoría"].isin(categorias)]

st.dataframe(df_filtrado)

# Métrica
st.metric(
    label="Total de Productos",
    value=len(df_filtrado)
)

# Gráfico de barras
st.subheader("Precio por Producto")

fig, ax = plt.subplots()
ax.bar(df_filtrado["Nombre"], df_filtrado["Precio"])
ax.set_xlabel("Producto")
ax.set_ylabel("Precio")
ax.set_title("Precio de los Productos")

st.pyplot(fig)