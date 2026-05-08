import streamlit as st
import pandas as pd
from joblib import load

# Configuración
st.set_page_config(
    page_title="Predicción Vehicular",
    layout="wide"
)

# Cargar modelo
modelo = load("svr_model-auto.joblib")

# CSS personalizado
st.markdown("""
<style>
.main {
    background: linear-gradient(135deg,#0f172a,#1e3a8a,#020617);
}

h1, h2, h3, p, label {
    color: white !important;
}

.block-container {
    padding-top: 2rem;
}

.result-box {
    background: linear-gradient(135deg,#06b6d4,#2563eb);
    padding: 30px;
    border-radius: 20px;
    text-align: center;
    color: white;
}

.info-box {
    background: white;
    padding: 25px;
    border-radius: 20px;
    color: black;
}
</style>
""", unsafe_allow_html=True)

# Título
st.markdown("<h1 style='text-align:center;'>Sistema Inteligente de Predicción Vehicular</h1>", unsafe_allow_html=True)

# Imagen
st.image(
    "https://autosaez.com/wp-content/uploads/2021/12/e13ec-06-audi-s2.webp",
    width=700
)

# Layout
col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("Parámetros")

    width = st.slider("Ancho", 60.0, 75.0, 65.5, 0.1)
    compression = st.slider("Relación de Compresión", 7.0, 25.0, 9.0, 0.1)
    length = st.slider("Longitud", 140.0, 230.0, 180.2, 0.1)
    wheel = st.slider("Distancia entre Ejes", 85.0, 130.0, 98.4, 0.1)
    rpm = st.slider("Pico RPM", 4000, 7000, 5200, 100)
    hp = st.slider("Caballos de Fuerza", 50, 350, 120, 5)
    engine = st.slider("Tamaño del Motor", 60, 400, 130, 5)

# Predicción
datos = pd.DataFrame([{
    'width': width,
    'compression-ratio': compression,
    'length': length,
    'wheel-base': wheel,
    'peak-rpm': rpm,
    'horsepower': hp,
    'engine-size': engine
}])

pred = modelo.predict(datos)[0]

with col2:
    st.markdown(f"""
    <div class="result-box">
        <h2>Precio estimado</h2>
        <h1>$ {pred:,.2f}</h1>
        <p>Predicción en tiempo real con SVR</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="info-box">
        <h2>Análisis del Modelo</h2>
        <ul>
            <li>SVR optimizado con GridSearchCV</li>
            <li>Cross Validation</li>
            <li>Imputación de datos faltantes</li>
            <li>Selección de variables importantes</li>
            <li>Evaluación MAE</li>
            <li>Modelo serializado con Joblib</li>
        </ul>
        <p>
        Este sistema predice el precio de un vehículo
        basado en características técnicas del automóvil.
        </p>
    </div>
    """, unsafe_allow_html=True)