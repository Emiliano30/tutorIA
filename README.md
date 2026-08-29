# 🧠 TutorIA Dev — Entrega Final

**IA: Entretejiendo Imaginación y Algoritmos**

Sistema de prompts encadenados para el onboarding técnico de desarrolladores/as junior, implementado como POC en un notebook de Google Colab.

- **Autor:** Emiliano Fioquetti
- **Curso:** Inteligencia Artificial: Generación de Prompts
- **Comisión:** 95970

## Abrir en Google Colab

Reemplazá `usuario/repo` por la ruta real de este repositorio:

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/usuario/repo/blob/main/TutorIA_Dev_EntregaFinal.ipynb)

## Contenido de este repositorio

- `TutorIA_Dev_EntregaFinal.ipynb`: notebook con la POC completa — título, resumen, introducción, objetivos, metodología, herramientas y técnicas de Fast Prompting, implementación de las 5 etapas, resultados, conclusiones y referencias.
- `README.md`: este archivo.

## Herramientas utilizadas

- **Texto (diagnóstico, ruta de aprendizaje, ejercicios, feedback, prompt de imagen):** [Groq](https://console.groq.com), a través de un endpoint compatible con la API de OpenAI. Modelo usado: `openai/gpt-oss-120b`.
- **Imagen (material visual de apoyo):** [Hugging Face Inference](https://huggingface.co/docs/inference-providers), a través de la librería `huggingface_hub`. Modelo principal: `black-forest-labs/FLUX.1-schnell`, con `stabilityai/stable-diffusion-xl-base-1.0` como respaldo automático si el primero no está disponible. Se usa un nivel gratuito para evitar el costo de la API de DALL·E.
- **Interactividad:** `ipywidgets`, para cargar el stack, las respuestas del diagnóstico y el código a evaluar sin editar las celdas.

Todo el flujo, incluida la generación de la imagen, corre automáticamente dentro del notebook: el tema de la imagen se arma a partir de la debilidad detectada en el diagnóstico de cada persona junior, no de un tema fijo.

## Cómo usarlo

1. Abrí el notebook en Google Colab (botón de arriba, o subiéndolo manualmente).
2. Ejecutá las celdas en orden.
3. Vas a necesitar dos API keys gratuitas:
   - **Groq:** [console.groq.com](https://console.groq.com)
   - **Hugging Face:** [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)

   El notebook las pide con `getpass()` al momento de ejecutar cada celda — no vienen guardadas en el archivo ni en ningún "secreto" de Colab, así que quien lo corra tiene que cargar las suyas.
4. En la Etapa 1 vas a responder un cuestionario interactivo de opción múltiple (sin respuestas precargadas): tu nivel, fortalezas y debilidades se calculan automáticamente en Python a partir de lo que realmente respondas, y ese resultado real es el que alimenta las Etapas 2, 3 y 4.
5. En la Etapa 5 vas a resolver el ejercicio generado en la Etapa 3 (no hay código de ejemplo precargado) y pegar tu propia solución para recibir feedback.
6. Al final del notebook vas a ver un resumen con el total de llamadas a la API realizadas en un ciclo completo de onboarding (texto + imagen).

> ⚠️ Nunca se debe pegar una API key directamente en una celda de código ni subirla al repositorio: al ser público, cualquiera podría copiarla. Por eso todas las keys se cargan en tiempo de ejecución con `getpass()`.

## Resumen del proyecto

El onboarding técnico de desarrolladores junior suele ser informal, lento y dependiente de la disponibilidad de mentores senior. TutorIA Dev propone un tutor personalizado basado en un flujo de 5 prompts encadenados (diagnóstico → ruta de aprendizaje → ejercicios → material visual → evaluación de cierre), diseñado para minimizar la cantidad de consultas a la API y para complementar, no reemplazar, a los mentores humanos.
