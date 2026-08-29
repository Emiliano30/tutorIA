"""
TutorIA Dev — Aplicación Streamlit
Autor: Emiliano Fioquetti
Curso: Inteligencia Artificial: Generación de Prompts — Comisión 95970

Convierte el notebook TutorIA_Dev_EntregaFinal en una app Streamlit funcional.
El estado fluye entre etapas usando st.session_state (equivalente a las variables
globales del notebook original).
"""

import json
import io
import os
import streamlit as st
from openai import OpenAI

# ─── Configuración de página ───────────────────────────────────────────────────
st.set_page_config(
    page_title="TutorIA Dev",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Design System (stitch_tutoria_dev_landing_page) ──────────────────────────
CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600&family=Space+Grotesk:wght@600;700&family=JetBrains+Mono&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@24,400,0,0&display=swap');

/* ── Variables del design system ── */
:root {
    --color-background:               #051424;
    --color-surface:                  #051424;
    --color-surface-dim:              #051424;
    --color-surface-bright:           #2c3a4c;
    --color-surface-container-lowest: #010f1f;
    --color-surface-container-low:    #0d1c2d;
    --color-surface-container:        #122131;
    --color-surface-container-high:   #1c2b3c;
    --color-surface-container-highest:#273647;
    --color-surface-variant:          #273647;
    --color-on-surface:               #d4e4fa;
    --color-on-surface-variant:       #bbc9cd;
    --color-outline:                  #859397;
    --color-outline-variant:          #3c494c;
    --color-primary:                  #8aebff;
    --color-on-primary:               #00363e;
    --color-primary-container:        #22d3ee;
    --color-primary-fixed-dim:        #2fd9f4;
    --color-secondary:                #d2bbff;
    --color-on-secondary:             #3f008e;
    --color-secondary-container:      #6001d1;
    --color-tertiary:                 #d0ddff;
    --color-tertiary-container:       #a5c1ff;
    --color-error:                    #ffb4ab;
    --color-error-container:          #93000a;
    --color-on-error-container:       #ffdad6;
    --font-display:    'Space Grotesk', sans-serif;
    --font-body:       'Inter', sans-serif;
    --font-code:       'JetBrains Mono', monospace;
}

/* ── Reset global Streamlit ── */
html, body, [class*="css"] {
    font-family: var(--font-body);
    background-color: var(--color-background) !important;
    color: var(--color-on-surface) !important;
}

/* Ocultar decoraciones Streamlit */
#MainMenu, footer, .stDeployButton, header[data-testid="stHeader"] {
    display: none !important;
}

/* Scroll container */
.block-container {
    padding: 0 !important;
    max-width: 100% !important;
}

/* ── Hero header ── */
.tutoria-hero {
    position: relative;
    width: 100%;
    overflow: hidden;
    padding: 60px 24px 48px;
    background: var(--color-background);
    text-align: center;
}
.tutoria-hero::before {
    content: '';
    position: absolute;
    inset: 0;
    background-image:
        linear-gradient(to right, #1E293B 1px, transparent 1px),
        linear-gradient(to bottom, #1E293B 1px, transparent 1px);
    background-size: 48px 48px;
    opacity: 0.3;
    pointer-events: none;
}
.tutoria-hero::after {
    content: '';
    position: absolute;
    top: 50%; left: 50%;
    transform: translate(-50%, -50%);
    width: 60%; height: 60%;
    background: radial-gradient(ellipse, rgba(138,235,255,0.08) 0%, transparent 70%);
    pointer-events: none;
}
.hero-badge {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 6px 16px;
    border-radius: 9999px;
    background: rgba(18,33,49,0.7);
    border: 1px solid rgba(60,73,76,0.5);
    backdrop-filter: blur(12px);
    margin-bottom: 24px;
    font-family: var(--font-code);
    font-size: 13px;
    color: var(--color-on-surface-variant);
}
.hero-badge .dot {
    width: 8px; height: 8px;
    border-radius: 50%;
    background: var(--color-primary);
    animation: pulse 2s infinite;
}
.hero-title {
    font-family: var(--font-display);
    font-size: clamp(32px, 5vw, 48px);
    font-weight: 700;
    line-height: 1.1;
    letter-spacing: -0.02em;
    color: var(--color-on-surface);
    margin-bottom: 16px;
    position: relative;
    z-index: 1;
}
.hero-title .accent {
    color: var(--color-primary);
    text-shadow: 0 0 30px rgba(138,235,255,0.4);
}
.hero-subtitle {
    font-family: var(--font-body);
    font-size: 18px;
    font-weight: 400;
    line-height: 1.6;
    color: var(--color-on-surface-variant);
    max-width: 680px;
    margin: 0 auto 32px;
    position: relative;
    z-index: 1;
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: var(--color-surface-container-low) !important;
    border-right: 1px solid var(--color-outline-variant) !important;
}
[data-testid="stSidebar"] * {
    color: var(--color-on-surface) !important;
}
[data-testid="stSidebar"] .sidebar-logo {
    font-family: var(--font-display);
    font-size: 22px;
    font-weight: 700;
    color: var(--color-on-surface) !important;
    margin-bottom: 4px;
}
[data-testid="stSidebar"] .sidebar-logo .accent {
    color: var(--color-primary) !important;
}
[data-testid="stSidebar"] .sidebar-section {
    font-family: var(--font-display);
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--color-on-surface-variant) !important;
    margin: 20px 0 8px;
}

/* ── Input fields ── */
[data-testid="stTextInput"] input,
[data-testid="stTextArea"] textarea,
[data-testid="stSelectbox"] select {
    background: var(--color-surface-container-lowest) !important;
    border: 1px solid var(--color-outline-variant) !important;
    border-radius: 8px !important;
    color: var(--color-on-surface) !important;
    font-family: var(--font-code) !important;
    font-size: 13px !important;
}
[data-testid="stTextInput"] input:focus,
[data-testid="stTextArea"] textarea:focus {
    border-color: var(--color-primary) !important;
    box-shadow: 0 0 0 2px rgba(138,235,255,0.15) !important;
}
[data-testid="stTextInput"] label,
[data-testid="stTextArea"] label {
    color: var(--color-on-surface-variant) !important;
    font-family: var(--font-display) !important;
    font-size: 12px !important;
    font-weight: 600 !important;
    letter-spacing: 0.05em !important;
    text-transform: uppercase !important;
}

/* ── Tabs ── */
[data-testid="stTabs"] [role="tablist"] {
    background: var(--color-surface-container-low) !important;
    border-bottom: 1px solid var(--color-outline-variant) !important;
    padding: 0 24px !important;
    gap: 0 !important;
}
[data-testid="stTabs"] button[role="tab"] {
    font-family: var(--font-display) !important;
    font-size: 13px !important;
    font-weight: 600 !important;
    color: var(--color-on-surface-variant) !important;
    background: transparent !important;
    border: none !important;
    border-bottom: 2px solid transparent !important;
    padding: 14px 20px !important;
    transition: all 0.2s !important;
}
[data-testid="stTabs"] button[role="tab"]:hover {
    color: var(--color-on-surface) !important;
    background: rgba(138,235,255,0.04) !important;
}
[data-testid="stTabs"] button[role="tab"][aria-selected="true"] {
    color: var(--color-primary) !important;
    border-bottom-color: var(--color-primary) !important;
    background: transparent !important;
}
[data-testid="stTabPanel"] {
    padding: 32px 24px !important;
    background: var(--color-background) !important;
}

/* ── Buttons ── */
[data-testid="stButton"] button {
    background: linear-gradient(135deg, var(--color-primary), var(--color-primary-container)) !important;
    color: var(--color-on-primary) !important;
    border: none !important;
    border-radius: 8px !important;
    font-family: var(--font-display) !important;
    font-size: 14px !important;
    font-weight: 600 !important;
    padding: 10px 24px !important;
    cursor: pointer !important;
    box-shadow: 0 0 20px rgba(34,211,238,0.2) !important;
    transition: all 0.2s !important;
}
[data-testid="stButton"] button:hover {
    box-shadow: 0 0 30px rgba(34,211,238,0.4) !important;
    transform: translateY(-1px) !important;
}
[data-testid="stButton"] button:disabled {
    background: var(--color-surface-container) !important;
    color: var(--color-on-surface-variant) !important;
    box-shadow: none !important;
    transform: none !important;
    cursor: not-allowed !important;
}

/* ── Radio buttons ── */
[data-testid="stRadio"] label {
    color: var(--color-on-surface) !important;
    font-family: var(--font-body) !important;
}
[data-testid="stRadio"] div[role="radiogroup"] {
    gap: 8px !important;
}

/* ── Markdown ── */
.stMarkdown h1, .stMarkdown h2, .stMarkdown h3, .stMarkdown h4 {
    font-family: var(--font-display) !important;
    color: var(--color-on-surface) !important;
}
.stMarkdown p, .stMarkdown li {
    font-family: var(--font-body) !important;
    color: var(--color-on-surface-variant) !important;
    line-height: 1.6 !important;
}
.stMarkdown code {
    font-family: var(--font-code) !important;
    background: var(--color-surface-container) !important;
    color: var(--color-primary) !important;
    padding: 2px 6px !important;
    border-radius: 4px !important;
}
.stMarkdown pre {
    background: var(--color-surface-container-low) !important;
    border: 1px solid var(--color-outline-variant) !important;
    border-radius: 8px !important;
}
.stMarkdown table {
    width: 100% !important;
    border-collapse: collapse !important;
}
.stMarkdown th {
    background: var(--color-surface-container-high) !important;
    color: var(--color-primary) !important;
    font-family: var(--font-display) !important;
    font-size: 12px !important;
    font-weight: 600 !important;
    letter-spacing: 0.05em !important;
    text-transform: uppercase !important;
    padding: 12px 16px !important;
    border: 1px solid var(--color-outline-variant) !important;
}
.stMarkdown td {
    background: var(--color-surface-container-low) !important;
    color: var(--color-on-surface-variant) !important;
    font-family: var(--font-body) !important;
    font-size: 14px !important;
    padding: 10px 16px !important;
    border: 1px solid var(--color-outline-variant) !important;
}
.stMarkdown tr:hover td {
    background: var(--color-surface-container) !important;
}

/* ── Custom cards ── */
.stage-card {
    background: var(--color-surface-container);
    border: 1px solid var(--color-outline-variant);
    border-radius: 12px;
    padding: 24px;
    margin-bottom: 20px;
    position: relative;
    overflow: hidden;
}
.stage-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; bottom: 0;
    width: 3px;
    background: linear-gradient(180deg, var(--color-primary), var(--color-primary-container));
}
.stage-card.secondary::before {
    background: linear-gradient(180deg, var(--color-secondary), var(--color-secondary-container));
}
.stage-card.error::before {
    background: var(--color-error);
}
.stage-title {
    font-family: var(--font-display);
    font-size: 20px;
    font-weight: 700;
    color: var(--color-on-surface);
    margin-bottom: 8px;
}
.stage-description {
    font-family: var(--font-body);
    font-size: 14px;
    color: var(--color-on-surface-variant);
    line-height: 1.6;
    margin-bottom: 20px;
}

/* ── Badges ── */
.badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 4px 12px;
    border-radius: 9999px;
    font-family: var(--font-display);
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    margin-bottom: 12px;
}
.badge-primary {
    background: rgba(138,235,255,0.1);
    color: var(--color-primary);
    border: 1px solid rgba(138,235,255,0.2);
}
.badge-secondary {
    background: rgba(210,187,255,0.1);
    color: var(--color-secondary);
    border: 1px solid rgba(210,187,255,0.2);
}
.badge-success {
    background: rgba(74,222,128,0.1);
    color: #4ade80;
    border: 1px solid rgba(74,222,128,0.2);
}
.badge-warning {
    background: rgba(251,191,36,0.1);
    color: #fbbf24;
    border: 1px solid rgba(251,191,36,0.2);
}
.badge-error {
    background: rgba(255,180,171,0.1);
    color: var(--color-error);
    border: 1px solid rgba(255,180,171,0.2);
}

/* ── Perfil result cards ── */
.profile-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
    gap: 16px;
    margin: 20px 0;
}
.profile-item {
    background: var(--color-surface-container-low);
    border: 1px solid var(--color-outline-variant);
    border-radius: 10px;
    padding: 16px;
    text-align: center;
}
.profile-item .label {
    font-family: var(--font-display);
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--color-on-surface-variant);
    margin-bottom: 8px;
}
.profile-item .value {
    font-family: var(--font-display);
    font-size: 22px;
    font-weight: 700;
    color: var(--color-primary);
}
.profile-item .value.secondary {
    color: var(--color-secondary);
    font-size: 15px;
}
.profile-item .value.error {
    color: var(--color-error);
    font-size: 15px;
}

/* ── Alert blocks ── */
.alert {
    display: flex;
    align-items: flex-start;
    gap: 12px;
    padding: 14px 18px;
    border-radius: 8px;
    margin: 12px 0;
    font-family: var(--font-body);
    font-size: 14px;
    line-height: 1.5;
}
.alert-info {
    background: rgba(138,235,255,0.06);
    border: 1px solid rgba(138,235,255,0.2);
    color: var(--color-primary);
}
.alert-warning {
    background: rgba(251,191,36,0.06);
    border: 1px solid rgba(251,191,36,0.2);
    color: #fbbf24;
}
.alert-error {
    background: rgba(255,180,171,0.06);
    border: 1px solid rgba(255,180,171,0.2);
    color: var(--color-error);
}
.alert-success {
    background: rgba(74,222,128,0.06);
    border: 1px solid rgba(74,222,128,0.2);
    color: #4ade80;
}

/* ── API counter ── */
.api-counter {
    background: var(--color-surface-container-lowest);
    border: 1px solid var(--color-outline-variant);
    border-radius: 10px;
    padding: 16px;
    margin-top: 16px;
}
.api-counter .counter-title {
    font-family: var(--font-display);
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--color-on-surface-variant);
    margin-bottom: 12px;
}
.api-counter .counter-number {
    font-family: var(--font-display);
    font-size: 36px;
    font-weight: 700;
    color: var(--color-primary);
    text-shadow: 0 0 20px rgba(138,235,255,0.3);
    line-height: 1;
}
.api-counter .counter-label {
    font-family: var(--font-body);
    font-size: 12px;
    color: var(--color-on-surface-variant);
    margin-top: 4px;
}
.api-log-entry {
    display: flex;
    justify-content: space-between;
    padding: 6px 0;
    border-bottom: 1px solid var(--color-outline-variant);
    font-family: var(--font-code);
    font-size: 12px;
    color: var(--color-on-surface-variant);
}
.api-log-entry:last-child {
    border-bottom: none;
}
.api-log-entry .etapa {
    color: var(--color-primary);
}

/* ── Question card ── */
.question-card {
    background: var(--color-surface-container-low);
    border: 1px solid var(--color-outline-variant);
    border-radius: 10px;
    padding: 20px 24px;
    margin-bottom: 16px;
    transition: border-color 0.2s;
}
.question-card:hover {
    border-color: rgba(138,235,255,0.3);
}
.question-number {
    font-family: var(--font-display);
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 0.08em;
    color: var(--color-primary);
    text-transform: uppercase;
    margin-bottom: 8px;
}
.question-topic {
    display: inline-block;
    font-family: var(--font-code);
    font-size: 10px;
    padding: 2px 8px;
    border-radius: 4px;
    background: rgba(138,235,255,0.08);
    color: var(--color-primary);
    border: 1px solid rgba(138,235,255,0.15);
    margin-left: 8px;
}
.question-text {
    font-family: var(--font-body);
    font-size: 16px;
    font-weight: 600;
    color: var(--color-on-surface);
    line-height: 1.5;
    margin-bottom: 16px;
}

/* ── Divider ── */
.section-divider {
    height: 1px;
    background: linear-gradient(to right, transparent, var(--color-outline-variant), transparent);
    margin: 32px 0;
}

/* ── Footer ── */
.tutoria-footer {
    background: var(--color-surface-container-lowest);
    border-top: 1px solid rgba(60,73,76,0.3);
    padding: 32px 24px;
    text-align: center;
    margin-top: 48px;
}
.tutoria-footer .footer-brand {
    font-family: var(--font-display);
    font-size: 14px;
    font-weight: 600;
    color: var(--color-on-surface-variant);
    margin-bottom: 8px;
}
.tutoria-footer .footer-brand .accent {
    color: var(--color-primary);
}

/* ── Animaciones ── */
@keyframes pulse {
    0%, 100% { opacity: 1; transform: scale(1); }
    50% { opacity: 0.6; transform: scale(0.9); }
}
@keyframes glow-fade-in {
    from { opacity: 0; transform: translateY(10px); }
    to   { opacity: 1; transform: translateY(0); }
}
.fade-in {
    animation: glow-fade-in 0.4s ease forwards;
}

/* ── Spinner ── */
[data-testid="stSpinner"] {
    color: var(--color-primary) !important;
}

/* ── Success/Error messages ── */
[data-testid="stAlert"] {
    border-radius: 8px !important;
    background: var(--color-surface-container) !important;
    border-color: var(--color-outline-variant) !important;
}

/* ── Imagen generada ── */
[data-testid="stImage"] img {
    border-radius: 12px;
    border: 1px solid var(--color-outline-variant);
    box-shadow: 0 0 40px rgba(138,235,255,0.1);
}

/* ── Progress bar ── */
[data-testid="stProgress"] > div > div {
    background: linear-gradient(90deg, var(--color-primary), var(--color-secondary)) !important;
}
</style>
"""

st.markdown(CSS, unsafe_allow_html=True)

# ─── Estado inicial ────────────────────────────────────────────────────────────
def init_state():
    # Leer credenciales desde variables de entorno (configuradas en Streamlit Cloud)
    groq_key = os.environ.get("GROQ_API_KEY", "")
    hf_token = os.environ.get("HUGGINGFACEHUB_API_TOKEN", "")

    defaults = {
        "groq_api_key":       groq_key,
        "hf_token":           hf_token,
        "client":             None,
        "preguntas":          [],
        "respuestas":         {},
        "perfil":             None,
        "ruta_aprendizaje":   None,
        "ejercicio":          None,
        "debilidad_principal": None,
        "prompt_imagen":      None,
        "imagen_bytes":       None,
        "feedback":           None,
        "api_call_count":     0,
        "api_call_log":       [],
        "cuestionario_generado": False,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

    # Inicializar el cliente Groq automáticamente si la key está disponible
    if st.session_state.get("client") is None and st.session_state.get("groq_api_key"):
        st.session_state.client = OpenAI(
            api_key=st.session_state.groq_api_key,
            base_url="https://api.groq.com/openai/v1",
        )

init_state()

# ─── Constantes ───────────────────────────────────────────────────────────────
MODEL = "openai/gpt-oss-120b"
MODELOS_IMAGEN = [
    "black-forest-labs/FLUX.1-schnell",
    "stabilityai/stable-diffusion-xl-base-1.0",
]
TEMAS_LEGIBLES = {
    "fundamentos": "Fundamentos del lenguaje",
    "git":         "Git",
    "framework":   "React (o el framework principal del stack)",
    "apis":        "Consumo de APIs REST",
}

# ─── Función central del LLM ──────────────────────────────────────────────────
def call_llm(system_prompt: str, user_prompt: str, temperature: float = 0.3, etapa: str = None) -> str:
    """Única puerta de entrada al modelo. Cuenta llamadas para medir costos."""
    if st.session_state.client is None:
        st.error("⚠️ La variable de entorno GROQ_API_KEY no está configurada en Streamlit Cloud.")
        st.stop()

    response = st.session_state.client.chat.completions.create(
        model=MODEL,
        temperature=temperature,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user",   "content": user_prompt},
        ],
    )
    st.session_state.api_call_count += 1
    st.session_state.api_call_log.append({
        "etapa":  etapa or "—",
        "tokens": response.usage.total_tokens,
    })
    return response.choices[0].message.content

# ─── Lógica Etapa 1 ───────────────────────────────────────────────────────────
SYSTEM_DIAGNOSTICO = """Actuá como un evaluador técnico senior que realiza el diagnóstico de onboarding
de un/a desarrollador/a junior que se incorpora a un equipo con el stack indicado. Generá un
cuestionario de opción múltiple de 10 preguntas (2 o 3 por cada uno de estos temas: fundamentos del
lenguaje, control de versiones con Git, el framework/librería principal, y APIs REST), cada una con
4 opciones y una sola correcta.

Devolvé EXCLUSIVAMENTE un JSON válido (sin texto adicional, sin markdown) con esta forma exacta:
[
  {"id": 1, "tema": "fundamentos", "pregunta": "...", "opciones": ["...", "...", "...", "..."], "correcta": 0},
  ...
]
El campo "tema" debe ser exactamente uno de: "fundamentos", "git", "framework", "apis".
El campo "correcta" es el índice (0 a 3) de la opción correcta dentro de "opciones"."""


def generar_diagnostico(stack: str) -> list:
    user_prompt = f"Stack del equipo: {stack}."
    raw = call_llm(SYSTEM_DIAGNOSTICO, user_prompt, temperature=0.3, etapa="diagnostico")
    raw_limpio = raw.strip().strip("`")
    if raw_limpio.startswith("json"):
        raw_limpio = raw_limpio[4:].strip()
    return json.loads(raw_limpio)


def corregir_diagnostico(preguntas: list, respuestas: dict) -> dict | None:
    """Corrección local sin llamada a la API."""
    sin_responder = [p["id"] for p in preguntas if respuestas.get(p["id"]) is None]
    if sin_responder:
        return None

    aciertos_por_tema = {}
    total_por_tema = {}
    correctas = 0

    for p in preguntas:
        elegido_idx = p["opciones"].index(respuestas[p["id"]])
        es_correcta = elegido_idx == p["correcta"]
        correctas += int(es_correcta)
        tema = p["tema"]
        total_por_tema[tema] = total_por_tema.get(tema, 0) + 1
        aciertos_por_tema[tema] = aciertos_por_tema.get(tema, 0) + int(es_correcta)

    if correctas >= 8:
        nivel = "avanzado"
    elif correctas >= 5:
        nivel = "intermedio"
    else:
        nivel = "inicial"

    fortalezas, debilidades = [], []
    for tema, total in total_por_tema.items():
        ratio = aciertos_por_tema[tema] / total
        etiqueta = TEMAS_LEGIBLES.get(tema, tema)
        if ratio >= 0.66:
            fortalezas.append(etiqueta)
        else:
            debilidades.append(etiqueta)

    if not debilidades:
        debilidades = [TEMAS_LEGIBLES.get(min(aciertos_por_tema, key=aciertos_por_tema.get), "React")]

    return {
        "nivel":       nivel,
        "correctas":   f"{correctas}/10",
        "fortalezas":  fortalezas,
        "debilidades": debilidades,
    }

# ─── Lógica Etapa 2 ───────────────────────────────────────────────────────────
SYSTEM_RUTA = """Actuá como responsable de formación técnica. Vas a recibir un perfil de una persona
junior entre corchetes. Generá un plan de aprendizaje de 3 semanas, organizado por semana y día,
con objetivos concretos, un recurso recomendado por tema y un hito de práctica al final de cada semana.
Devolvé el resultado ÚNICAMENTE en formato de tabla Markdown con estas columnas exactas:
Semana | Día | Objetivo | Recurso | Hito

Ejemplo del formato esperado (una fila, no la copies literal, es solo referencia de formato):
| 1 | 1-2 | Repasar fundamentos de X | Documentación oficial | Mini ejercicio práctico |"""


def generar_ruta(perfil_dict: dict) -> str:
    user_prompt = f"[perfil = {json.dumps(perfil_dict, ensure_ascii=False)}]"
    return call_llm(SYSTEM_RUTA, user_prompt, temperature=0.4, etapa="ruta")

# ─── Lógica Etapa 3 ───────────────────────────────────────────────────────────
SYSTEM_EJERCICIO = """Actuá como mentor técnico. Generá un ejercicio práctico de dificultad intermedia
para reforzar el tema de debilidad indicado. Incluí: la consigna, un fragmento de código inicial con
un error intencional relacionado al tema, y una guía de tres pistas progresivas (sin dar la solución
directa) para que la persona junior pueda resolverlo por sí misma."""


def generar_ejercicio(debilidad: str) -> str:
    user_prompt = f"Tema de debilidad a reforzar: {debilidad}."
    return call_llm(SYSTEM_EJERCICIO, user_prompt, temperature=0.7, etapa="ejercicio")

# ─── Lógica Etapa 4 ───────────────────────────────────────────────────────────
SYSTEM_IMAGEN = """Actuá como director de arte especializado en infografías corporativas para material
de onboarding técnico. Redactá en español un prompt detallado y profesional para un modelo de
generación de imágenes, sobre el tema indicado. El prompt debe especificar EXPLÍCITAMENTE:

- Estilo: ilustración vectorial plana (flat design) de calidad profesional, similar al estilo de
  onboarding de productos SaaS modernos.
- Paleta de colores: 3 a 4 colores coordinados, tonos suaves y modernos, fondo blanco o gris muy claro.
- Composición: 5 elementos/íconos distintos conectados por flechas finas y numeradas, distribuidos
  de forma equilibrada, con espacio en blanco (whitespace) generoso alrededor.
- Calidad: alta resolución, bordes limpios, sombras suaves sutiles, sensación premium y minimalista.
- Restricción crítica: SIN NINGÚN TEXTO NI PALABRAS dentro de la imagen (los modelos de imagen
  renderizan mal el texto) — solo íconos, formas y números.

Devolvé solo el prompt final, en un párrafo, lo más específico posible."""


def generar_prompt_imagen(tema: str) -> str:
    user_prompt = f"Tema a representar: {tema}."
    return call_llm(SYSTEM_IMAGEN, user_prompt, temperature=0.5, etapa="imagen_prompt")


def generar_imagen(prompt: str) -> bytes | None:
    try:
        from huggingface_hub import InferenceClient
    except ImportError:
        st.error("Instalá `huggingface_hub` para usar esta función.")
        return None

    if not st.session_state.hf_token:
        st.error("⚠️ Configurá tu Hugging Face token en el sidebar.")
        return None

    client_img = InferenceClient(api_key=st.session_state.hf_token)
    for modelo in MODELOS_IMAGEN:
        try:
            imagen = client_img.text_to_image(prompt, model=modelo)
            st.session_state.api_call_count += 1
            st.session_state.api_call_log.append({"etapa": "imagen_generacion", "tokens": "—", "modelo": modelo})
            img_bytes = io.BytesIO()
            imagen.save(img_bytes, format="PNG")
            img_bytes.seek(0)
            return img_bytes.read()
        except Exception as e:
            st.warning(f"No se pudo generar con `{modelo}`: {e}")
    return None

# ─── Lógica Etapa 5 ───────────────────────────────────────────────────────────
SYSTEM_FEEDBACK = """Actuá como líder técnico evaluando el cierre de una etapa de onboarding. Vas a
recibir la consigna del ejercicio que se le pidió resolver a la persona junior y el código que entregó
como solución, ambos delimitados con triple comilla. Redactá un feedback estructurado en tres partes,
usando exactamente estos encabezados en negrita: **Bien resuelto:**, **A mejorar:**, **Próximo tema a
reforzar:**. Sé concreto, con ejemplo de cómo mejorar cuando corresponda, y mantené un tono
constructivo y cercano."""


def generar_feedback(consigna: str, codigo: str) -> str:
    user_prompt = (
        f"Consigna del ejercicio:\n\n```\n{consigna}\n```\n\n"
        f"Código entregado como solución:\n\n```\n{codigo}\n```"
    )
    return call_llm(SYSTEM_FEEDBACK, user_prompt, temperature=0.2, etapa="feedback")

# ═══════════════════════════════════════════════════════════════════════════════
# SIDEBAR
# ═══════════════════════════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown(
        '<div class="sidebar-logo">Tutor<span class="accent">IA</span> Dev</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div style="font-family:\'JetBrains Mono\',monospace;font-size:11px;color:#bbc9cd;margin-bottom:20px;">'
        'v1.0 — Entrega Final</div>',
        unsafe_allow_html=True,
    )

    # Estado de conexión (las keys se cargan desde variables de entorno)
    st.markdown('<div class="sidebar-section">🔌 Estado de conexión</div>', unsafe_allow_html=True)
    if st.session_state.client:
        st.markdown(
            '<div class="alert alert-success" style="margin-top:8px;">✓ Groq conectado</div>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            '<div class="alert alert-warning" style="margin-top:8px;">⚠ GROQ_API_KEY no configurada</div>',
            unsafe_allow_html=True,
        )

    if st.session_state.hf_token:
        st.markdown(
            '<div class="alert alert-success" style="margin-top:8px;">✓ Hugging Face conectado</div>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            '<div class="alert alert-warning" style="margin-top:8px;">⚠ HF token no configurado (Etapa 4)</div>',
            unsafe_allow_html=True,
        )

    st.markdown('<div class="sidebar-section">📊 Uso de API</div>', unsafe_allow_html=True)
    st.markdown(
        f"""
        <div class="api-counter">
            <div class="counter-title">Llamadas realizadas</div>
            <div class="counter-number">{st.session_state.api_call_count}</div>
            <div class="counter-label">de máx. 6 por ciclo completo</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if st.session_state.api_call_log:
        st.markdown('<div class="sidebar-section">Detalle</div>', unsafe_allow_html=True)
        for entrada in st.session_state.api_call_log:
            tokens = entrada.get("tokens", "—")
            modelo = entrada.get("modelo", "")
            label = f'{entrada["etapa"]}' + (f' · {modelo.split("/")[-1]}' if modelo else "")
            st.markdown(
                f'<div class="api-log-entry"><span class="etapa">{label}</span>'
                f'<span>{tokens} tok</span></div>',
                unsafe_allow_html=True,
            )

    if st.session_state.api_call_count > 0:
        if st.button("🔄 Reiniciar sesión", use_container_width=True):
            keys_to_keep = {"groq_api_key", "hf_token", "client"}
            for k in list(st.session_state.keys()):
                if k not in keys_to_keep:
                    del st.session_state[k]
            init_state()
            st.rerun()

    st.markdown(
        '<div style="margin-top:24px;font-family:\'Inter\',sans-serif;font-size:11px;'
        'color:#3c494c;text-align:center;">Emiliano Fioquetti · Comisión 95970</div>',
        unsafe_allow_html=True,
    )

# ═══════════════════════════════════════════════════════════════════════════════
# HERO HEADER
# ═══════════════════════════════════════════════════════════════════════════════
st.markdown(
    """
    <div class="tutoria-hero">
        <div class="hero-badge">
            <span class="dot"></span>
            TutorIA Dev v1.0 · Sistema de Prompt Chain
        </div>
        <div class="hero-title">
            El onboarding técnico no debería<br>depender de quién esté libre hoy
        </div>
        <div class="hero-subtitle">
            Diagnóstico adaptativo · Ruta personalizada · Ejercicios · Material visual · Feedback de cierre
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ═══════════════════════════════════════════════════════════════════════════════
# TABS PRINCIPALES
# ═══════════════════════════════════════════════════════════════════════════════
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🔍 1 · Diagnóstico",
    "🗺️ 2 · Ruta de aprendizaje",
    "💻 3 · Ejercicio práctico",
    "🎨 4 · Material visual",
    "📝 5 · Evaluación y feedback",
])

# ═══════════════════════════════════════════════════════════════════════════════
# ETAPA 1 — DIAGNÓSTICO
# ═══════════════════════════════════════════════════════════════════════════════
with tab1:
    st.markdown(
        """
        <div class="stage-card">
            <div class="badge badge-primary">texto → texto · 1 llamada a la API</div>
            <div class="stage-title">Etapa 1 — Diagnóstico de conocimientos previos</div>
            <div class="stage-description">
                El modelo genera un cuestionario de opción múltiple de 10 preguntas adaptado al stack
                seleccionado. La corrección es <strong>local en Python</strong>, sin llamadas adicionales
                a la API: el nivel, las fortalezas y las debilidades que alimentan el resto del flujo
                salen de tus respuestas reales.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col_stack, col_btn = st.columns([3, 1])
    with col_stack:
        stack = st.text_input(
            "Stack tecnológico",
            value="JavaScript, React y Node.js",
            placeholder="Ej: Python, Django y PostgreSQL",
        )
    with col_btn:
        st.markdown("<br>", unsafe_allow_html=True)
        generar_btn = st.button(
            "Generar cuestionario",
            disabled=not st.session_state.client,
            use_container_width=True,
        )

    if generar_btn:
        if not stack.strip():
            st.markdown('<div class="alert alert-error">⚠ Ingresá un stack tecnológico.</div>', unsafe_allow_html=True)
        else:
            with st.spinner("Generando cuestionario..."):
                try:
                    preguntas = generar_diagnostico(stack.strip())
                    st.session_state.preguntas = preguntas
                    st.session_state.respuestas = {}
                    st.session_state.perfil = None
                    st.session_state.cuestionario_generado = True
                    # Limpiar etapas posteriores al regenerar
                    st.session_state.ruta_aprendizaje = None
                    st.session_state.ejercicio = None
                    st.session_state.prompt_imagen = None
                    st.session_state.imagen_bytes = None
                    st.session_state.feedback = None
                    st.rerun()
                except Exception as e:
                    st.markdown(
                        f'<div class="alert alert-error">Error al generar el cuestionario: {e}</div>',
                        unsafe_allow_html=True,
                    )

    # ── Cuestionario interactivo ──
    if st.session_state.cuestionario_generado and st.session_state.preguntas:
        st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)
        st.markdown(
            '<div class="badge badge-primary">📋 Cuestionario generado — respondé las 10 preguntas</div>',
            unsafe_allow_html=True,
        )

        preguntas = st.session_state.preguntas
        for p in preguntas:
            tema_display = TEMAS_LEGIBLES.get(p["tema"], p["tema"])
            st.markdown(
                f"""
                <div class="question-card">
                    <div class="question-number">
                        Pregunta {p['id']} de {len(preguntas)}
                        <span class="question-topic">{tema_display}</span>
                    </div>
                    <div class="question-text">{p['pregunta']}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            respuesta_actual = st.session_state.respuestas.get(p["id"])
            opciones = [None] + p["opciones"]
            opciones_labels = ["— Seleccioná una opción —"] + p["opciones"]
            idx_actual = 0
            if respuesta_actual in p["opciones"]:
                idx_actual = p["opciones"].index(respuesta_actual) + 1

            seleccion = st.radio(
                label=f"Pregunta {p['id']}",
                options=opciones_labels,
                index=idx_actual,
                key=f"radio_{p['id']}",
                label_visibility="collapsed",
            )
            if seleccion != "— Seleccioná una opción —":
                st.session_state.respuestas[p["id"]] = seleccion
            elif p["id"] in st.session_state.respuestas:
                del st.session_state.respuestas[p["id"]]

        # ── Botón de corrección ──
        respondidas = sum(
            1 for p in preguntas
            if st.session_state.respuestas.get(p["id"]) is not None
            and st.session_state.respuestas.get(p["id"]) != "— Seleccioná una opción —"
        )
        progreso = respondidas / len(preguntas)
        st.progress(progreso, text=f"Respondidas: {respondidas}/{len(preguntas)}")

        st.markdown("<br>", unsafe_allow_html=True)
        col_corr, _ = st.columns([1, 2])
        with col_corr:
            corregir_btn = st.button(
                "✅ Corregir diagnóstico",
                disabled=(respondidas < len(preguntas)),
                use_container_width=True,
            )

        if respondidas < len(preguntas):
            st.markdown(
                f'<div class="alert alert-warning">⚠ Faltan {len(preguntas) - respondidas} preguntas por responder.</div>',
                unsafe_allow_html=True,
            )

        if corregir_btn:
            perfil = corregir_diagnostico(preguntas, st.session_state.respuestas)
            if perfil:
                st.session_state.perfil = perfil
                st.session_state.debilidad_principal = perfil["debilidades"][0] if perfil["debilidades"] else "React"
                st.rerun()

    # ── Mostrar perfil resultado ──
    if st.session_state.perfil:
        perfil = st.session_state.perfil
        nivel_color = {
            "avanzado":   "badge-success",
            "intermedio": "badge-warning",
            "inicial":    "badge-error",
        }.get(perfil["nivel"], "badge-primary")

        st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)
        st.markdown(
            f'<div class="badge {nivel_color}">✓ Perfil generado — corrección local, sin llamadas a la API</div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            f"""
            <div class="profile-grid">
                <div class="profile-item">
                    <div class="label">Nivel detectado</div>
                    <div class="value">{perfil['nivel'].capitalize()}</div>
                </div>
                <div class="profile-item">
                    <div class="label">Puntaje</div>
                    <div class="value">{perfil['correctas']}</div>
                </div>
                <div class="profile-item">
                    <div class="label">Fortalezas</div>
                    <div class="value secondary">{'<br>'.join(perfil['fortalezas']) if perfil['fortalezas'] else '—'}</div>
                </div>
                <div class="profile-item">
                    <div class="label">Debilidades</div>
                    <div class="value error">{'<br>'.join(perfil['debilidades']) if perfil['debilidades'] else '—'}</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown(
            '<div class="alert alert-success">✓ Etapa 1 completada. Avanzá a la pestaña <strong>2 · Ruta de aprendizaje</strong>.</div>',
            unsafe_allow_html=True,
        )

# ═══════════════════════════════════════════════════════════════════════════════
# ETAPA 2 — RUTA DE APRENDIZAJE
# ═══════════════════════════════════════════════════════════════════════════════
with tab2:
    st.markdown(
        """
        <div class="stage-card">
            <div class="badge badge-primary">texto → texto · 1 llamada a la API</div>
            <div class="stage-title">Etapa 2 — Ruta de aprendizaje personalizada</div>
            <div class="stage-description">
                Traduce el perfil de la Etapa 1 en un plan de 3 semanas con objetivos, recursos y hitos
                de práctica. Usa el resultado real del diagnóstico: no vuelve a preguntarle al modelo
                cuál es el nivel.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if not st.session_state.perfil:
        st.markdown(
            '<div class="alert alert-warning">⚠ Completá la <strong>Etapa 1 — Diagnóstico</strong> primero.</div>',
            unsafe_allow_html=True,
        )
    else:
        perfil = st.session_state.perfil
        st.markdown(
            f"""
            <div class="stage-card" style="margin-bottom:24px;">
                <div class="badge badge-success">Perfil recibido de Etapa 1</div>
                <div style="font-family:'JetBrains Mono',monospace;font-size:13px;color:#bbc9cd;margin-top:8px;">
                    Nivel: <span style="color:#8aebff;">{perfil['nivel']}</span> &nbsp;·&nbsp;
                    Score: <span style="color:#8aebff;">{perfil['correctas']}</span> &nbsp;·&nbsp;
                    Debilidad foco: <span style="color:#ffb4ab;">{', '.join(perfil['debilidades'])}</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        if not st.session_state.ruta_aprendizaje:
            col_btn2, _ = st.columns([1, 2])
            with col_btn2:
                if st.button("Generar ruta de aprendizaje", use_container_width=True):
                    with st.spinner("Generando plan de 3 semanas..."):
                        try:
                            ruta = generar_ruta(perfil)
                            st.session_state.ruta_aprendizaje = ruta
                            st.rerun()
                        except Exception as e:
                            st.markdown(
                                f'<div class="alert alert-error">Error: {e}</div>',
                                unsafe_allow_html=True,
                            )
        else:
            st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)
            st.markdown(
                '<div class="badge badge-success">✓ Ruta generada</div>',
                unsafe_allow_html=True,
            )
            st.markdown(st.session_state.ruta_aprendizaje)
            st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)

            col_regen, _ = st.columns([1, 3])
            with col_regen:
                if st.button("🔄 Regenerar ruta", use_container_width=True):
                    with st.spinner("Regenerando..."):
                        try:
                            st.session_state.ruta_aprendizaje = generar_ruta(perfil)
                            st.rerun()
                        except Exception as e:
                            st.markdown(f'<div class="alert alert-error">Error: {e}</div>', unsafe_allow_html=True)

            st.markdown(
                '<div class="alert alert-success">✓ Etapa 2 completada. Avanzá a la pestaña <strong>3 · Ejercicio práctico</strong>.</div>',
                unsafe_allow_html=True,
            )

# ═══════════════════════════════════════════════════════════════════════════════
# ETAPA 3 — EJERCICIO PRÁCTICO
# ═══════════════════════════════════════════════════════════════════════════════
with tab3:
    st.markdown(
        """
        <div class="stage-card">
            <div class="badge badge-primary">texto → texto · 1 llamada a la API · temperatura 0.7</div>
            <div class="stage-title">Etapa 3 — Ejercicio práctico de código</div>
            <div class="stage-description">
                Genera un ejercicio con consigna, fragmento de código con error intencional y tres
                pistas progresivas sin dar la solución directa. Foco automático en la primera debilidad
                detectada en el diagnóstico.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if not st.session_state.perfil:
        st.markdown(
            '<div class="alert alert-warning">⚠ Completá la <strong>Etapa 1 — Diagnóstico</strong> primero.</div>',
            unsafe_allow_html=True,
        )
    else:
        debilidad = st.session_state.debilidad_principal or st.session_state.perfil["debilidades"][0]
        st.markdown(
            f"""
            <div class="stage-card" style="margin-bottom:24px;">
                <div class="badge badge-error">Tema de debilidad detectado en Etapa 1</div>
                <div style="font-family:'Space Grotesk',sans-serif;font-size:20px;font-weight:700;
                    color:#ffb4ab;margin-top:8px;">{debilidad}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        if not st.session_state.ejercicio:
            col_btn3, _ = st.columns([1, 2])
            with col_btn3:
                if st.button("Generar ejercicio práctico", use_container_width=True):
                    with st.spinner(f"Generando ejercicio sobre '{debilidad}'..."):
                        try:
                            ejercicio = generar_ejercicio(debilidad)
                            st.session_state.ejercicio = ejercicio
                            st.rerun()
                        except Exception as e:
                            st.markdown(f'<div class="alert alert-error">Error: {e}</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)
            st.markdown(
                '<div class="badge badge-success">✓ Ejercicio generado</div>',
                unsafe_allow_html=True,
            )
            st.markdown(st.session_state.ejercicio)
            st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)

            col_regen3, _ = st.columns([1, 3])
            with col_regen3:
                if st.button("🔄 Regenerar ejercicio", use_container_width=True):
                    with st.spinner("Regenerando..."):
                        try:
                            st.session_state.ejercicio = generar_ejercicio(debilidad)
                            st.rerun()
                        except Exception as e:
                            st.markdown(f'<div class="alert alert-error">Error: {e}</div>', unsafe_allow_html=True)

            st.markdown(
                '<div class="alert alert-success">✓ Etapa 3 completada. Resolvé el ejercicio y luego avanzá a la <strong>Etapa 5 · Evaluación</strong>, o generá el material visual en la <strong>Etapa 4</strong>.</div>',
                unsafe_allow_html=True,
            )

# ═══════════════════════════════════════════════════════════════════════════════
# ETAPA 4 — MATERIAL VISUAL
# ═══════════════════════════════════════════════════════════════════════════════
with tab4:
    st.markdown(
        """
        <div class="stage-card secondary">
            <div class="badge badge-secondary">texto → imagen · 2 llamadas a la API</div>
            <div class="stage-title">Etapa 4 — Material visual de apoyo</div>
            <div class="stage-description">
                Encadena dos modelos: primero el LLM (Groq) redacta un prompt de imagen detallado
                a partir de la debilidad detectada en el diagnóstico; luego Hugging Face Inference
                genera la imagen (nivel gratuito, sin costo de DALL·E).
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if not st.session_state.perfil:
        st.markdown(
            '<div class="alert alert-warning">⚠ Completá la <strong>Etapa 1 — Diagnóstico</strong> primero.</div>',
            unsafe_allow_html=True,
        )
    else:
        debilidad = st.session_state.debilidad_principal or st.session_state.perfil["debilidades"][0]
        tema_imagen = f"el concepto de {debilidad} en el flujo de trabajo de desarrollo del equipo"

        st.markdown(
            f"""
            <div class="stage-card" style="margin-bottom:24px;">
                <div class="badge badge-error">Tema a visualizar (de Etapa 1)</div>
                <div style="font-family:'Space Grotesk',sans-serif;font-size:18px;font-weight:700;
                    color:#d0ddff;margin-top:8px;">{tema_imagen}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # ── Sub-paso 4a: Generar prompt de imagen ──
        if not st.session_state.prompt_imagen:
            col_p, _ = st.columns([1, 2])
            with col_p:
                if st.button("Generar prompt de imagen (LLM)", use_container_width=True):
                    with st.spinner("El LLM está redactando el prompt de imagen..."):
                        try:
                            prompt = generar_prompt_imagen(tema_imagen)
                            st.session_state.prompt_imagen = prompt
                            st.rerun()
                        except Exception as e:
                            st.markdown(f'<div class="alert alert-error">Error: {e}</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)
            st.markdown(
                '<div class="badge badge-success">✓ Prompt de imagen generado</div>',
                unsafe_allow_html=True,
            )
            st.markdown(
                f"""
                <div class="stage-card" style="margin-bottom:20px;">
                    <div style="font-family:'Inter',sans-serif;font-size:14px;
                        color:#bbc9cd;line-height:1.6;font-style:italic;">
                        {st.session_state.prompt_imagen}
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            # ── Sub-paso 4b: Generar imagen ──
            if not st.session_state.imagen_bytes:
                if not st.session_state.hf_token:
                    st.markdown(
                        '<div class="alert alert-warning">⚠ Ingresá tu <strong>Hugging Face token</strong> en el sidebar para generar la imagen.</div>',
                        unsafe_allow_html=True,
                    )
                col_img, _ = st.columns([1, 2])
                with col_img:
                    generar_img_btn = st.button(
                        "Generar imagen (Hugging Face)",
                        disabled=not st.session_state.hf_token,
                        use_container_width=True,
                    )
                if generar_img_btn:
                    with st.spinner("Generando imagen con Hugging Face Inference..."):
                        img_bytes = generar_imagen(st.session_state.prompt_imagen)
                        if img_bytes:
                            st.session_state.imagen_bytes = img_bytes
                            st.rerun()
                        else:
                            st.markdown(
                                '<div class="alert alert-error">No se pudo generar la imagen con ningún modelo disponible.</div>',
                                unsafe_allow_html=True,
                            )
            else:
                st.markdown(
                    '<div class="badge badge-success">✓ Imagen generada</div>',
                    unsafe_allow_html=True,
                )
                col_img_display, _ = st.columns([2, 1])
                with col_img_display:
                    st.image(
                        st.session_state.imagen_bytes,
                        caption=f"Material visual: {debilidad}",
                        use_container_width=True,
                    )
                st.markdown(
                    '<div class="alert alert-success">✓ Etapa 4 completada. Avanzá a la pestaña <strong>5 · Evaluación y feedback</strong>.</div>',
                    unsafe_allow_html=True,
                )

# ═══════════════════════════════════════════════════════════════════════════════
# ETAPA 5 — EVALUACIÓN Y FEEDBACK
# ═══════════════════════════════════════════════════════════════════════════════
with tab5:
    st.markdown(
        """
        <div class="stage-card">
            <div class="badge badge-primary">texto → texto · 1 llamada a la API · temperatura 0.2</div>
            <div class="stage-title">Etapa 5 — Evaluación y feedback de cierre</div>
            <div class="stage-description">
                Evaluá la solución al ejercicio generado en la Etapa 3. Pegá tu código abajo.
                El feedback se estructura en tres partes con temperatura baja (0.2) para mayor
                consistencia: <strong>Bien resuelto</strong>, <strong>A mejorar</strong>
                y <strong>Próximo tema a reforzar</strong>.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if not st.session_state.ejercicio:
        st.markdown(
            '<div class="alert alert-warning">⚠ Completá la <strong>Etapa 3 — Ejercicio práctico</strong> primero.</div>',
            unsafe_allow_html=True,
        )
    else:
        # Recordatorio del ejercicio
        with st.expander("📋 Recordatorio: ejercicio de la Etapa 3", expanded=False):
            st.markdown(st.session_state.ejercicio)

        st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)

        codigo_usuario = st.text_area(
            "Tu solución al ejercicio",
            placeholder="Pegá acá tu solución al ejercicio de la Etapa 3...",
            height=200,
            key="codigo_input",
        )

        col_fb, _ = st.columns([1, 2])
        with col_fb:
            fb_btn = st.button(
                "Generar feedback de cierre",
                disabled=not codigo_usuario.strip(),
                use_container_width=True,
            )

        if not codigo_usuario.strip():
            st.markdown(
                '<div class="alert alert-warning">⚠ Pegá tu solución antes de generar el feedback para no gastar una llamada con código vacío.</div>',
                unsafe_allow_html=True,
            )

        if fb_btn and codigo_usuario.strip():
            with st.spinner("Analizando tu solución..."):
                try:
                    feedback = generar_feedback(st.session_state.ejercicio, codigo_usuario)
                    st.session_state.feedback = feedback
                    st.rerun()
                except Exception as e:
                    st.markdown(f'<div class="alert alert-error">Error: {e}</div>', unsafe_allow_html=True)

        if st.session_state.feedback:
            st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)
            st.markdown(
                '<div class="badge badge-success">✓ Feedback generado</div>',
                unsafe_allow_html=True,
            )
            st.markdown(
                f"""
                <div class="stage-card" style="margin-bottom:0;">
                    <div class="stage-description" style="color:#d4e4fa;">
                """,
                unsafe_allow_html=True,
            )
            st.markdown(st.session_state.feedback)
            st.markdown("</div></div>", unsafe_allow_html=True)

            st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)
            st.markdown(
                '<div class="alert alert-success">🎉 ¡Ciclo completo de onboarding finalizado! Revisá el resumen de uso de API en el sidebar.</div>',
                unsafe_allow_html=True,
            )

# ═══════════════════════════════════════════════════════════════════════════════
# FOOTER
# ═══════════════════════════════════════════════════════════════════════════════
st.markdown(
    """
    <div class="tutoria-footer">
        <div class="footer-brand">
            Tutor<span class="accent">IA</span> Dev —
            Sistema de prompt chain para onboarding técnico
        </div>
        <div style="font-family:'Inter',sans-serif;font-size:12px;color:#3c494c;margin-top:4px;">
            Emiliano Fioquetti · IA: Generación de Prompts · Comisión 95970 · 2026
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)
