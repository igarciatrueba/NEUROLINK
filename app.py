import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# ============================================
# CONFIGURACIÓN DE PÁGINA Y ESTILOS
# ============================================
st.set_page_config(page_title="ECI-NeuroStock Pro", page_icon="🧠", layout="wide")

st.markdown("""
    <style>
    .main { background-color: #f8f9fa; }
    .stButton>button { background-color: #009639; color: white; width: 100%; }
    h1, h2, h3 { color: #004d1f; }
    .kpi-card {
        background-color: white;
        padding: 15px;
        border-radius: 10px;
        border-left: 5px solid #009639;
        box-shadow: 2px 2px 5px rgba(0,0,0,0.1);
        text-align: center;
    }
    .kpi-value { font-size: 24px; font-weight: bold; color: #333; }
    .kpi-label { font-size: 14px; color: #666; }
    </style>
    """, unsafe_allow_html=True)

# ============================================
# HEADER
# ============================================
col1, col2 = st.columns([1, 6])
with col1:
    st.markdown("<h1>🧠</h1>", unsafe_allow_html=True)
with col2:
    st.title("ECI-NeuroStock | Advanced DSS")
    st.caption("Sistema de Optimización de Inventario Basado en IA y Competencia en Tiempo Real")

# ============================================
# SIDEBAR: VARIABLES DE ENTRADA (MÁS COMPLETO)
# ============================================
with st.sidebar:
    st.header("🎛️ Variables del Escenario")

    st.subheader("1. Producto y Estado")
    product = st.selectbox("SKU Analizado", ["Abrigo Premium", "Sneakers Básicas", "Bañador Moda"])
    stock = st.number_input("Stock Físico Actual", value=500, step=50)

    st.markdown("---")
    st.subheader("2. Contexto Externo (IA Inputs)")
    weather = st.select_slider("Clima Previsto", ["Malo (Lluvia/Frío)", "Normal", "Bueno (Sol/Calor)"], value="Normal")
    event = st.selectbox("Evento Comercial", ["Ninguno", "Black Friday", "Rebajas", "Día de la Madre"])

    st.markdown("---")
    st.subheader("3. Mercado y Competencia (NUEVO)")
    # Variable nueva: Precio vs Amazon
    price_gap = st.slider(
        "Diferencial de Precio vs. Amazon",
        min_value=-30, max_value=30, value=0, format="%d%%",
        help="Si es positivo, somos más caros que Amazon. Si es negativo, somos más baratos."
    )

    # Variable nueva: Esfuerzo de Marketing
    marketing = st.radio("Campaña de Marketing Activa",
                         ["Orgánico (Sin anuncios)", "Ads Redes Sociales", "Campaña TV/Omnicanal"])

# ============================================
# LÓGICA DEL MOTOR (ALGORITMO SIMULADO)
# ============================================

# 1. Base Score
score = 50

# 2. Modificadores por Clima y Producto
if product == "Abrigo Premium":
    if weather == "Malo (Lluvia/Frío)":
        score += 30
    elif weather == "Bueno (Sol/Calor)":
        score -= 25
elif product == "Bañador Moda":
    if weather == "Bueno (Sol/Calor)":
        score += 35
    elif weather == "Malo (Lluvia/Frío)":
        score -= 30

# 3. Modificadores por Evento
if event == "Black Friday":
    score += 40
elif event == "Rebajas":
    score += 25

# 4. Modificadores por PRECIO (Clave en economía)
# Si somos más caros que Amazon (>0), la demanda baja. Si somos más baratos, sube.
score -= (price_gap * 1.5)

# 5. Modificadores por MARKETING
if marketing == "Ads Redes Sociales":
    score += 15
elif marketing == "Campaña TV/Omnicanal":
    score += 30

# Limitar Score 0-100
score = max(0, min(100, score))

# Generar datos de serie temporal para el gráfico (Simulación de 7 días)
dates = [datetime.today() + timedelta(days=i) for i in range(7)]
base_sales = int(score * 10)  # Venta base diaria
# Añadimos ruido aleatorio para que parezca real
daily_forecast = [int(base_sales * np.random.normal(1, 0.1)) for _ in range(7)]
total_forecast = sum(daily_forecast)

# Cálculos Financieros (Estimados)
avg_price = 80 if product == "Abrigo Premium" else (40 if product == "Sneakers Básicas" else 25)
estimated_revenue = total_forecast * avg_price

# ============================================
# VISUALIZACIÓN: PANEL PRINCIPAL
# ============================================

# FILA 1: KPIs RESUMEN
c1, c2, c3, c4 = st.columns(4)
c1.markdown(
    f'<div class="kpi-card"><div class="kpi-label">Demand Score (IA)</div><div class="kpi-value">{int(score)}/100</div></div>',
    unsafe_allow_html=True)
c2.markdown(
    f'<div class="kpi-card"><div class="kpi-label">Previsión 7 Días</div><div class="kpi-value">{total_forecast} uds</div></div>',
    unsafe_allow_html=True)
c3.markdown(
    f'<div class="kpi-card"><div class="kpi-label">Stock Actual</div><div class="kpi-value">{stock} uds</div></div>',
    unsafe_allow_html=True)
c4.markdown(
    f'<div class="kpi-card"><div class="kpi-label">Ingresos Proyectados</div><div class="kpi-value">{estimated_revenue}€</div></div>',
    unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# FILA 2: GRÁFICOS
col_left, col_right = st.columns([1, 2])

with col_left:
    st.subheader("Termómetro de Demanda")
    fig_gauge = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=score,
        delta={'reference': 50, 'increasing': {'color': "green"}},
        gauge={
            'axis': {'range': [0, 100]},
            'bar': {'color': "#004d1f"},
            'steps': [
                {'range': [0, 40], 'color': '#ffcbcb'},
                {'range': [40, 70], 'color': '#fff4cb'},
                {'range': [70, 100], 'color': '#cbffcd'}
            ]
        }
    ))
    fig_gauge.update_layout(height=300, margin=dict(l=20, r=20, t=20, b=20))
    st.plotly_chart(fig_gauge, use_container_width=True)

    # Explicación dinámica de factores
    st.info(
        f"**Factores Clave:** El precio {'elevado' if price_gap > 0 else 'competitivo'} frente a Amazon está {'frenando' if price_gap > 0 else 'impulsando'} la demanda. El impacto del marketing es {marketing}.")

with col_right:
    st.subheader("Curva de Demanda Prevista (Próx. 7 Días)")
    # Creamos un DataFrame para el gráfico
    df_chart = pd.DataFrame({'Fecha': dates, 'Ventas Previstas': daily_forecast})

    fig_line = px.line(df_chart, x='Fecha', y='Ventas Previstas', markers=True,
                       line_shape='spline', render_mode='svg')
    fig_line.update_traces(line_color='#009639', line_width=4)
    fig_line.update_layout(height=300, plot_bgcolor='white', yaxis=dict(showgrid=True, gridcolor='#eee'))

    # Añadimos una línea horizontal del stock promedio diario disponible
    stock_daily_limit = stock / 7
    fig_line.add_hline(y=stock_daily_limit, line_dash="dash", line_color="red", annotation_text="Límite Stock Diario")

    st.plotly_chart(fig_line, use_container_width=True)

# FILA 3: LA DECISIÓN (ALGORITMO PRESCRIPTIVO)
st.markdown("---")
st.subheader("🤖 Recomendación del DSS")

# Lógica de Decisión Final
if stock < total_forecast * 0.5:
    color_box = "#ffdddd"  # Rojo
    icon = "🚨"
    title = "ROTURA DE STOCK INMINENTE"
    action = f"El algoritmo detecta que la demanda ({total_forecast}) supera ampliamente tu stock ({stock}). Estás perdiendo {estimated_revenue - (stock * avg_price)}€ en ventas potenciales. **Acción: Solicitar envío urgente desde centro logístico.**"
elif stock > total_forecast * 2:
    color_box = "#fff4cb"  # Amarillo
    icon = "📉"
    title = "EXCESO DE INVENTARIO"
    action = f"Tienes el doble de stock ({stock}) del necesario para la semana ({total_forecast}). Coste de oportunidad alto. **Acción: Recomendamos bajar precio un 10% para igualar a Amazon o pausar pedidos.**"
else:
    color_box = "#ddffdd"  # Verde
    icon = "✅"
    title = "INVENTARIO OPTIMIZADO"
    action = "El nivel de stock está perfectamente alineado con la previsión de demanda generada por la IA. **Acción: Mantener estrategia actual.**"

st.markdown(f"""
<div style="background-color: {color_box}; padding: 20px; border-radius: 10px; border-left: 10px solid {color_box.replace('dd', 'aa').replace('cb', '99')};">
    <h3>{icon} {title}</h3>
    <p style="font-size: 18px;">{action}</p>
</div>
""", unsafe_allow_html=True)