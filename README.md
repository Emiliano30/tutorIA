<div align="center">

# 🧠 TutorIA Dev

### Sistema de onboarding técnico con IA generativa y prompt chaining

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/1_GP8BX8lvuvHpYF21TWa-23vk9lue0cO?usp=sharing)
[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://tutoria-dev.streamlit.app)
![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Groq](https://img.shields.io/badge/LLM-Groq%20%7C%20gpt--oss--120b-F55036?logo=groq&logoColor=white)
![Hugging Face](https://img.shields.io/badge/Im%C3%A1genes-Hugging%20Face-FFD21E?logo=huggingface&logoColor=black)
![License](https://img.shields.io/badge/Licencia-MIT-22c55e)

---

**Autor:** Emiliano Fioquetti &nbsp;·&nbsp; **Curso:** IA: Generación de Prompts &nbsp;·&nbsp; **Comisión:** 95970

</div>

---

## ¿Qué es TutorIA Dev?

El onboarding técnico de desarrolladores/as junior suele ser **informal, lento y dependiente de la disponibilidad de mentores senior**. TutorIA Dev propone un tutor personalizado basado en un flujo de **5 prompts encadenados** que adapta cada etapa al perfil real de quien lo usa — no a un nivel fijo predefinido.

> El diagnóstico no es decorativo: el nivel, las fortalezas y las debilidades que calcula en la Etapa 1 son los que alimentan automáticamente todas las etapas siguientes.

---

## ✨ El flujo de 5 etapas

| # | Etapa | Tipo | Llamadas a la API | Descripción |
|---|-------|------|:-----------------:|-------------|
| 1 | **Diagnóstico** | Texto → Texto | 1 | El LLM genera un cuestionario de 10 preguntas de opción múltiple adaptado al stack del equipo. La corrección es **100% local en Python**: sin costo extra de API. |
| 2 | **Ruta de aprendizaje** | Texto → Texto | 1 | Plan de 3 semanas con objetivos, recursos y hitos, generado a partir del perfil real de la Etapa 1. |
| 3 | **Ejercicio práctico** | Texto → Texto | 1 | Consigna + fragmento de código con error intencional + 3 pistas progresivas. Enfocado en la debilidad detectada. |
| 4 | **Material visual** | Texto → Imagen | 2 | El LLM redacta el prompt; Hugging Face Inference genera la imagen. Sin costo de DALL·E. |
| 5 | **Feedback de cierre** | Texto → Texto | 1 | Evaluación estructurada de la solución del ejercicio: *Bien resuelto / A mejorar / Próximo tema*. |
| | **Total** | | **≤ 6** | Un ciclo completo de onboarding en 6 llamadas a la API. |

---

## 🏗️ Arquitectura del proyecto

```
TutorIA Dev
├── TutorIA_Dev_EntregaFinal.ipynb   # POC completa en Google Colab
│   ├── ipywidgets para interactividad
│   └── getpass() para cargar las API keys en tiempo de ejecución
│
└── app.py                           # App Streamlit (desplegable en Streamlit Cloud)
    ├── Credenciales desde variables de entorno (sin inputs en la UI)
    ├── 5 pestañas — una por etapa
    ├── Contador de llamadas y log de tokens en el sidebar
    └── Sistema de diseño propio (CSS dark mode + Space Grotesk + JetBrains Mono)
```

### Stack técnico

| Componente | Tecnología |
|------------|------------|
| LLM (texto) | [Groq](https://console.groq.com) · modelo `openai/gpt-oss-120b` vía endpoint compatible OpenAI |
| Imágenes | [Hugging Face Inference](https://huggingface.co/docs/inference-providers) · `FLUX.1-schnell` con fallback a `stable-diffusion-xl-base-1.0` |
| App web | [Streamlit](https://streamlit.io) >= 1.35 |
| Interactividad (notebook) | `ipywidgets` |

---

## 🚀 Cómo usarlo

### Opción A — Google Colab (notebook)

1. Abrí el notebook con el botón de arriba o subilo manualmente a Colab.
2. Ejecutá las celdas **en orden**.
3. Cuando se te pida, ingresá tus API keys gratuitas:
   - **Groq:** [console.groq.com](https://console.groq.com)
   - **Hugging Face:** [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)
4. Respondé el cuestionario de la Etapa 1 — tu perfil se calcula automáticamente.
5. Seguí el flujo etapa por etapa hasta recibir tu feedback de cierre.

> ⚠️ Las keys se cargan con `getpass()` en tiempo de ejecución. **Nunca** las pegues directamente en una celda ni las subas al repositorio.

---

### Opción B — App Streamlit (desplegada en la nube)

La app está lista para desplegarse en **Streamlit Cloud** sin modificar código.

#### Deploy en Streamlit Cloud

1. Hacé fork del repositorio o conectá tu repo a [share.streamlit.io](https://share.streamlit.io).
2. En el panel de tu app, andá a **Settings → Secrets** y agregá:

```toml
GROQ_API_KEY = "gsk_xxxxxxxxxxxxxxxxxxxx"
HUGGINGFACEHUB_API_TOKEN = "hf_xxxxxxxxxxxxxxxxxxxx"
```

3. Seleccioná `app.py` como archivo principal.
4. ¡Listo! La app lee las keys desde las variables de entorno al iniciar — no hay inputs de credenciales en la UI.

#### Correrla localmente

```bash
# Instalar dependencias
pip install -r requirements.txt

# Configurar variables de entorno (PowerShell)
$env:GROQ_API_KEY="gsk_..."
$env:HUGGINGFACEHUB_API_TOKEN="hf_..."

# Iniciar la app
streamlit run app.py
```

---

## 📦 Dependencias

```
streamlit>=1.35.0
openai>=1.30.0
huggingface_hub>=0.23.0
Pillow>=10.0.0
```

---

## 📁 Contenido del repositorio

| Archivo | Descripción |
|---------|-------------|
| `TutorIA_Dev_EntregaFinal.ipynb` | POC completa: introducción, objetivos, metodología, implementación de las 5 etapas, resultados, conclusiones y referencias |
| `app.py` | App Streamlit lista para desplegar en Streamlit Cloud |
| `requirements.txt` | Dependencias de la app |
| `README.md` | Este archivo |

---

<div align="center">

Hecho con 🧠 por **Emiliano Fioquetti** · IA: Generación de Prompts · Comisión 95970 · 2026

</div>
