import streamlit as st
import json
import os
import pandas as pd
from datetime import datetime
import threading
from orchestrator import run_orchestrator

@st.cache_resource
def start_background_orchestrator():
    """Inicia o orquestrador em uma thread separada apenas uma vez por execução do servidor."""
    thread = threading.Thread(target=run_orchestrator, daemon=True)
    thread.start()
    return thread

# Inicia o orquestrador automaticamente
start_background_orchestrator()

st.set_page_config(
    page_title="ThermoCarbon AI | Observabilidade",
    page_icon="🔥",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Estilização CSS personalizada
st.markdown("""
<style>
    .main-title {
        color: #e11d48;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    .metric-card {
        background-color: #1e293b;
        padding: 15px;
        border-radius: 10px;
        border: 1px solid #334155;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06);
        transition: transform 0.2s;
    }
    .metric-card:hover {
        transform: scale(1.02);
    }
    .report-box {
        background-color: #0f172a;
        color: #38bdf8;
        padding: 20px;
        border-radius: 10px;
        font-family: monospace;
        border: 1px solid #0ea5e9;
        font-size: 0.9em;
    }
    .live-badge {
        background-color: #ef4444;
        color: white;
        padding: 4px 8px;
        border-radius: 4px;
        font-size: 0.8em;
        font-weight: bold;
        animation: pulse 2s infinite;
        display: inline-block;
        margin-left: 10px;
    }
    @keyframes pulse {
        0% { opacity: 1; }
        50% { opacity: 0.5; }
        100% { opacity: 1; }
    }
    hr {
        margin-top: 1rem;
        margin-bottom: 1rem;
        border: 0;
        border-top: 1px solid #334155;
    }
</style>
""", unsafe_allow_html=True)

STATE_FILE = "state.json"

@st.fragment(run_every="3s")
def render_dashboard_fragment():
    if not os.path.exists(STATE_FILE):
        st.warning("⚠️ Aguardando início do Orquestrador Autônomo. Execute `python orchestrator.py` no terminal.")
        return

    try:
        with open(STATE_FILE, "r", encoding="utf-8") as f:
            res = json.load(f)
    except Exception:
        st.info("Sincronizando leitura de dados...")
        return

    meta = res.get("_meta", {})
    qual = res.get("quality_prediction", {})
    interp = res.get("interpretation", {})
    cmd = res.get("control_command", {})
    formul = res.get("formulation", {})
    sensors = meta.get("sensor_frame", {})

    st.markdown("<h1 class='main-title'>🔥 ThermoCarbon AI <span class='live-badge'>● LIVE OBSERVABILITY</span></h1>", unsafe_allow_html=True)
    st.markdown(f"**Orquestração Autônoma Ativa** | Ciclo Atual: **{meta.get('cycle_count', 0)}** | Última Sincronização: {meta.get('timestamp', '')}")
    st.markdown("<hr>", unsafe_allow_html=True)

    # Painel de Sensores (Simulados)
    st.markdown("### 📡 Leituras Físicas (Tempo Real)")
    sc1, sc2, sc3, sc4 = st.columns(4)
    sc1.metric("Temperatura do Reator", f"{sensors.get('reactor_temperature_c', 0):.1f} °C")
    sc2.metric("Pressão Interna", f"{sensors.get('pressure_bar', 0):.2f} bar")
    sc3.metric("Umidade da Carga", f"{sensors.get('moisture_percent', 0):.1f} %")
    sc4.metric("Oxigênio Livre", f"{sensors.get('oxygen_percent', 0):.2f} %")

    st.markdown("<br>", unsafe_allow_html=True)
    
    # Painel Cognitivo
    st.markdown("### 🧠 Decisão Cognitiva")
    score = qual.get("quality_score_percent", 0)
    classif = qual.get("classification", "")
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown(f"<div class='metric-card'><p style='margin:0;color:#94a3b8'>Score Qualidade Estimado</p><h2 style='margin:0;color:#4ade80'>{score}%</h2><small>{classif.upper()}</small></div>", unsafe_allow_html=True)
    with col2:
        state = interp.get("process_state", "").replace("_", " ").title()
        st.markdown(f"<div class='metric-card'><p style='margin:0;color:#94a3b8'>Estado Interpretado</p><h2 style='margin:0;color:#60a5fa'>{state}</h2></div>", unsafe_allow_html=True)
    with col3:
        temp = cmd.get('temperature_setpoint_c', 0)
        st.markdown(f"<div class='metric-card'><p style='margin:0;color:#94a3b8'>Temperatura Setpoint (Alvo)</p><h2 style='margin:0;color:#f87171'>{temp} °C</h2></div>", unsafe_allow_html=True)
    with col4:
        vapor = cmd.get('vapor_flow_setpoint_kg_h', 0)
        st.markdown(f"<div class='metric-card'><p style='margin:0;color:#94a3b8'>Fluxo de Vapor (Alvo)</p><h2 style='margin:0;color:#c084fc'>{vapor} kg/h</h2></div>", unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    tab1, tab2, tab3 = st.tabs(["🧪 Formulação Adaptativa", "📄 Relatório Técnico", "📊 Estado Bruto (JSON)"])
    
    with tab1:
        st.markdown("A inteligência calculou a seguinte formulação ótima para as condições atuais:")
        components = formul.get("components", [])
        if components:
            df = pd.DataFrame(components)
            df.columns = ["Material", "Função/Papel", "Fração Mássica (%)"]
            st.dataframe(df, use_container_width=True, hide_index=True)
            
        col_f1, col_f2 = st.columns(2)
        with col_f1:
            st.info(f"**Área Superficial Prevista:** {formul.get('predicted_surface_area_m2_g', 0):.2f} m²/g")
            st.info(f"**Carbono Fixo Estimado:** {formul.get('estimated_fixed_carbon_percent', 0):.2f}%")
        with col_f2:
            st.info(f"**Cinzas Estimadas:** {formul.get('estimated_ash_percent', 0):.2f}%")
            st.info(f"**Rendimento Carbonáceo:** {formul.get('estimated_char_yield_g_per_kg', 0):.2f} g/kg")

    with tab2:
        st.markdown(f"<div class='report-box'>{res.get('technical_report', '').replace(chr(10), '<br>')}</div>", unsafe_allow_html=True)

    with tab3:
        st.json(res)

# Ponto de entrada do renderizador de fragmento
render_dashboard_fragment()

