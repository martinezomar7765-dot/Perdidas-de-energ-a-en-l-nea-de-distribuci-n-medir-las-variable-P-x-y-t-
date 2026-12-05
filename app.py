import streamlit as st
import pandas as pd

from modules.electricidad import calcular_circuito
from modules.integrales import calcular_integral_doble
from modules.gradientes import calcular_gradiente

from modules.graficas import (
    grafica_ohm,
    grafica_superficie,
    grafica_contorno,
    grafica_campo_vectorial
)

from modules.exportacion import csv_bytes, png_bytes


# ==========================================
# CONFIGURACIÓN GENERAL
# ==========================================

st.set_page_config(
    page_title="ElectroSim Pro",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# DISEÑO VISUAL
# ==========================================

st.markdown("""
<style>

.stApp {
    background: #0b1220;
    color: #eef4ff;
}

[data-testid="stSidebar"] {
    background: #111c30;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

div[data-testid="stMetric"] {
    background: #16243a;
    border: 1px solid #263c5b;
    padding: 16px;
    border-radius: 13px;
}

div.stButton > button,
div.stDownloadButton > button {
    background: #2563eb;
    color: white;
    border: 0;
    border-radius: 9px;
    font-weight: 650;
}

div.stButton > button:hover,
div.stDownloadButton > button:hover {
    background: #1d4ed8;
    color: white;
}

.card {
    background: linear-gradient(145deg,#16243a,#101a2b);
    border: 1px solid #263c5b;
    border-radius: 14px;
    padding: 18px;
    min-height: 120px;
}

.small-muted {
    color: #9fb1ca;
    font-size: .92rem;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# MEMORIA DE RESULTADOS
# ==========================================

if "electrical_results" not in st.session_state:
    st.session_state.electrical_results = None


# ==========================================
# BARRA LATERAL
# ==========================================

with st.sidebar:

    st.title("⚡ ElectroSim Pro")

    st.caption(
        "Simulación eléctrica y modelado matemático"
    )

    page = st.radio(
        "NAVEGACIÓN",
        [
            "Inicio",
            "Análisis eléctrico",
            "Integrales dobles",
            "Gradientes",
            "Visualización científica",
            "Exportar resultados",
            "Acerca del proyecto"
        ]
    )

    st.divider()

    st.caption("Proyecto académico · Versión 1.0")


# ==========================================
# INICIO
# ==========================================

if page == "Inicio":

    st.title("⚡ ElectroSim Pro")

    st.subheader(
        "Laboratorio virtual de análisis eléctrico "
        "y cálculo multivariable"
    )

    st.markdown(
        '<p class="small-muted">'
        'Explora parámetros, calcula magnitudes y '
        'visualiza modelos matemáticos de forma interactiva.'
        '</p>',
        unsafe_allow_html=True
    )

    c1, c2, c3 = st.columns(3)

    c1.metric("Módulos", "6")
    c2.metric("Visualización", "2D + 3D")
    c3.metric("Exportación", "CSV + PNG")

    st.divider()

    a, b = st.columns(2)

    with a:

        st.markdown("""
        <div class="card">
        <h3>⚡ Análisis eléctrico</h3>
        <p>Modelo de circuito resistivo DC:
        ley de Ohm, potencia y pérdidas Joule.</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="card">
        <h3>∫ Integrales dobles</h3>
        <p>Evaluación numérica de funciones
        en regiones rectangulares.</p>
        </div>
        """, unsafe_allow_html=True)

    with b:

        st.markdown("""
        <div class="card">
        <h3>∇ Gradientes</h3>
        <p>Derivadas parciales, vector gradiente
        y magnitud.</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="card">
        <h3>📊 Visualización científica</h3>
        <p>Curvas de nivel, superficies
        y campos vectoriales.</p>
        </div>
        """, unsafe_allow_html=True)

    st.info(
        "Comienza en «Análisis eléctrico» y modifica "
        "los controles para generar resultados."
    )


# ==========================================
# ANÁLISIS ELÉCTRICO
# ==========================================

elif page == "Análisis eléctrico":

    st.title("⚡ Análisis eléctrico")

    st.write(
        "Modelo educativo de un circuito resistivo "
        "de corriente directa (DC)."
    )

    left, right = st.columns([1, 1.4])

    with left:

        st.subheader("Parámetros del circuito")

        voltage = st.slider(
            "Voltaje de alimentación (V)",
            1.0, 240.0, 120.0, 1.0
        )

        resistance = st.slider(
            "Resistencia de carga (Ω)",
            1.0, 500.0, 24.0, 1.0
        )

        current_factor = st.slider(
            "Factor de carga",
            0.10, 1.00, 1.00, 0.05,
            help="Escala la corriente respecto "
                 "a la corriente nominal V/R."
        )

        nominal_current = voltage / resistance

        current = nominal_current * current_factor

        st.caption(
            f"Corriente nominal según V/R: "
            f"{nominal_current:.3f} A"
        )

        st.caption(
            f"Corriente simulada: {current:.3f} A"
        )

        results = calcular_circuito(
            voltage,
            current,
            resistance
        )

        st.session_state.electrical_results = results

    with right:

        st.subheader("Indicadores calculados")

        m1, m2 = st.columns(2)

        m1.metric(
            "Corriente",
            f"{results['corriente_A']:.3f} A"
        )

        m2.metric(
            "Potencia de entrada",
            f"{results['potencia_VI_W']:.2f} W"
        )

        m3, m4 = st.columns(2)

        m3.metric(
            "Pérdidas Joule",
            f"{results['perdidas_Joule_W']:.2f} W"
        )

        m4.metric(
            "Caída en la carga",
            f"{results['caida_tension_V']:.2f} V"
        )

        st.caption(
            "En este modelo ideal de una sola resistencia, "
            "la potencia disipada en la carga coincide con I²R."
        )

    st.divider()

    st.subheader("Curva característica V-I")

    st.plotly_chart(
        grafica_ohm(resistance),
        use_container_width=True
    )

    st.subheader("Detalle del modelo")

    st.dataframe(
        pd.DataFrame([results]),
        use_container_width=True,
        hide_index=True
    )


# ==========================================
# INTEGRALES DOBLES
# ==========================================

elif page == "Integrales dobles":

    st.title("∫ Integrales dobles")

    st.latex(r"\int_a^b\int_c^d (x+y)\,dy\,dx")

    st.write(
        "Calcula numéricamente la integral de "
        "f(x,y) = x + y sobre una región rectangular."
    )

    c1, c2 = st.columns(2)

    with c1:

        a = st.number_input(
            "Límite inferior de x",
            value=0.0
        )

        b = st.number_input(
            "Límite superior de x",
            value=1.0
        )

    with c2:

        c = st.number_input(
            "Límite inferior de y",
            value=0.0
        )

        d = st.number_input(
            "Límite superior de y",
            value=1.0
        )

    if st.button("CALCULAR INTEGRAL"):

        try:

            value, error = calcular_integral_doble(
                a, b, c, d
            )

            st.success(
                f"Resultado numérico: {value:.8f}"
            )

            st.caption(
                f"Estimación del error numérico: {error:.2e}"
            )

            exact = (
                ((b*b-a*a)/2)*(d-c)
                +
                (b-a)*((d*d-c*c)/2)
            )

            st.write(
                f"Comprobación analítica: **{exact:.8f}**"
            )

        except ValueError as exc:

            st.error(str(exc))


# ==========================================
# GRADIENTES
# ==========================================

elif page == "Gradientes":

    st.title("∇ Gradientes y derivadas parciales")

    st.latex(
        r"f(x,y)=x^2+y^2 \qquad \nabla f=(2x,2y)"
    )

    x = st.slider(
        "Coordenada x",
        -10.0, 10.0, 2.0, 0.5
    )

    y = st.slider(
        "Coordenada y",
        -10.0, 10.0, 3.0, 0.5
    )

    result = calcular_gradiente(x, y)

    a, b, c = st.columns(3)

    a.metric(
        "f(x,y)",
        f"{result['funcion']:.3f}"
    )

    b.metric(
        "∂f/∂x",
        f"{result['gx']:.3f}"
    )

    c.metric(
        "∂f/∂y",
        f"{result['gy']:.3f}"
    )

    st.metric(
        "Magnitud del gradiente",
        f"{result['magnitud']:.3f}"
    )

    st.plotly_chart(
        grafica_campo_vectorial(point=(x, y)),
        use_container_width=True
    )


# ==========================================
# VISUALIZACIÓN CIENTÍFICA
# ==========================================

elif page == "Visualización científica":

    st.title("📊 Visualización científica")

    kind = st.selectbox(
        "Selecciona una visualización",
        [
            "Superficie 3D de potencia",
            "Curvas de nivel",
            "Campo vectorial"
        ]
    )

    if kind == "Superficie 3D de potencia":

        st.plotly_chart(
            grafica_superficie(),
            use_container_width=True
        )

        st.caption(
            "Superficie P = V × I. "
            "Los ejes representan voltaje, corriente y potencia."
        )

    elif kind == "Curvas de nivel":

        st.plotly_chart(
            grafica_contorno(),
            use_container_width=True
        )

        st.caption(
            "Curvas de nivel de f(x,y) = x² + y²."
        )

    else:

        st.plotly_chart(
            grafica_campo_vectorial(),
            use_container_width=True
        )

        st.caption(
            "Campo vectorial del gradiente "
            "de f(x,y) = x² + y²."
        )


# ==========================================
# EXPORTAR RESULTADOS
# ==========================================

elif page == "Exportar resultados":

    st.title("📁 Exportación de resultados")

    result = st.session_state.electrical_results

    if result is None:

        st.warning(
            "Primero entra en Análisis eléctrico "
            "para generar resultados."
        )

    else:

        st.dataframe(
            pd.DataFrame([result]),
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "DESCARGAR DATOS CSV",
            csv_bytes(result),
            "electrosim_resultados.csv",
            "text/csv"
        )

        st.download_button(
            "DESCARGAR GRÁFICA PNG",
            png_bytes(result),
            "electrosim_curva_ohm.png",
            "image/png"
        )

        st.success(
            "Los archivos se generan al descargarlos; "
            "no se guardan automáticamente en el equipo."
        )


# ==========================================
# ACERCA DEL PROYECTO
# ==========================================

elif page == "Acerca del proyecto":

    st.title("Acerca de ElectroSim Pro")

    st.write("""
    **ElectroSim Pro** es una aplicación académica
    desarrollada en Python para estudiar un modelo
    resistivo de corriente directa y conceptos de
    cálculo multivariable mediante visualizaciones
    interactivas.
    """)

    st.subheader("Tecnologías")

    st.write(
        "Python · Streamlit · NumPy · SciPy · "
        "SymPy · Pandas · Plotly · Matplotlib"
    )

    st.subheader("Alcance y limitaciones")

    st.warning(
        "Los cálculos representan modelos matemáticos "
        "educativos. No sustituyen mediciones, diseño "
        "certificado ni validación de instalaciones "
        "eléctricas reales."
    )

    st.divider()

    st.caption(
        "ElectroSim Pro · Proyecto académico · Versión 1.0"
    )