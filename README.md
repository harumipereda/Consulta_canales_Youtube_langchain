# Consulta sobre Canales de YouTube con LangChain y Gemini

Este proyecto es una implementación práctica utilizando el framework **LangChain** y el modelo **Gemini 1.5 Flash** (a través de la API de Google Generative AI) para interactuar de forma bimodal (texto e imágenes) con Inteligencia Artificial.

El script principal realiza dos tareas:
1. Recomienda canales de YouTube especializados en smartphones basándose en una consulta de lenguaje natural.
2. Analiza de manera multimodal una imagen técnica local (`datos/ejemplo.jpg`) y describe detalladamente su estructura, elementos y estilo visual.

---

## 🛠️ Requisitos previos

Antes de comenzar, asegúrate de tener instalado:
* **Python 3.10+**
* Un entorno virtual de Python (en este proyecto llamado `.venv-gemini-3`)
* Una clave de API de **Google Gemini** (puedes obtenerla en [Google AI Studio](https://aistudio.google.com/))

---

## 📂 Estructura del Proyecto

La estructura recomendada para el correcto funcionamiento del proyecto es la siguiente:

```text
D:\ONE\Consult_sobre_canales_Youtube_lanch_chain\
└── lang_chain\
    ├── .env                     # Variables de entorno (API Keys)
    ├── lang_chain.py            # Script principal de ejecución
    ├── my_keys.py               # Cargador de variables de entorno y claves API
    ├── my_models.py             # Definición de variables con nombres de modelos
    ├── my_helper.py             # Funciones auxiliares (codificación de imágenes, etc.)
    └── datos\
        └── ejemplo.jpg  # Imagen para el análisis multimodal