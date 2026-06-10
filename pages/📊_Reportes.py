import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from datetime import date

# Configuración de la página
st.set_page_config(
    page_title="Reportes",
    page_icon="📊"
)

# Título principal
st.title("📊 Dashboards y Reportes")

# KPIs
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="Ventas Totales",
        value="$25,000,000"
    )

with col2:
    st.metric(
        label="Clientes Activos",
        value="1,250"
    )

with col3:
    st.metric(
        label="Productos Vendidos",
        value="3,450"
    )

# Datos de ejemplo para ventas por mes
ventas = pd.DataFrame({
    "Mes": [
        "Ene", "Feb", "Mar", "Abr",
        "May", "Jun", "Jul", "Ago",
        "Sep", "Oct", "Nov", "Dic"
    ],
    "Ventas": [
        1200, 1500, 1800, 1700,
        2100, 2500, 2300, 2800,
        3000, 3200, 3500, 4000
    ]
})

# Gráfico de líneas
st.subheader("📈 Ventas por Mes")

fig, ax = plt.subplots()
ax.plot(
    ventas["Mes"],
    ventas["Ventas"],
    marker="o"
)
ax.set_xlabel("Mes")
ax.set_ylabel("Ventas")
ax.set_title("Evolución de Ventas")

st.pyplot(fig)

# Selector de rango de fechas
st.subheader("📅 Seleccionar Rango de Fechas")

rango_fechas = st.date_input(
    "Seleccione un rango:",
    value=(date(2025, 1, 1), date(2025, 12, 31))
)

st.write("Rango seleccionado:", rango_fechas)

# Botón de descarga
st.subheader("⬇️ Descargar Reporte")

csv = ventas.to_csv(index=False)

st.download_button(
    label="Descargar Reporte CSV",
    data=csv,
    file_name="reporte_ventas.csv",
    mime="text/csv"
)