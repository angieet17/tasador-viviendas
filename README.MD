# 🏠 Tasador de Viviendas y Laboratorio de Machine Learning

Repositorio educativo para aprender y aplicar técnicas de carga de datos, aprendizaje automático, APIs y aplicaciones web con Python. 🐍🤖

El proyecto contiene varios módulos independientes:

- 🏠 Tasador de viviendas con Django y FastAPI.
- 🩺 Clasificación clínica generada con Random Forest y una interfaz Streamlit.
- 👁️ Detección de rostros en tiempo real con OpenCV y Django.
- 🤖 Chatbot básico para Telegram.
- 📊 Cuadernos de ejemplo para cargar datos desde archivos, APIs y sitios web.

## 🌐 Demos en línea

| Módulo | Servicio | Enlace |
|---|---|---|
| 🌲 Clasificador clínico (Random Forest) | Streamlit Community Cloud | [randomforest2.streamlit.app](https://randomforest2.streamlit.app/) |
| 🏠 Tasador de viviendas, frontend (Django) | Railway | [tasador-viviendas-production-c6ae54f0.up.railway.app](https://tasador-viviendas-production-c6ae54f0.up.railway.app/) |
| ⚡ Tasador de viviendas, backend (FastAPI) | Railway | [tasador-viviendas-production.up.railway.app](https://tasador-viviendas-production.up.railway.app/) |
| 📖 Documentación de la API | Railway | [/docs](https://tasador-viviendas-production.up.railway.app/docs) |
| 👁️ Detección de rostros (Django + OpenCV) | Vercel | [deteccion-rostros.vercel.app](https://deteccion-rostros.vercel.app/) |

## 📚 Contenido

- [🏗️ Arquitectura general](#️-arquitectura-general)
- [📁 Estructura del proyecto](#-estructura-del-proyecto)
- [⚙️ Requisitos](#️-requisitos)
- [🔧 Configuración inicial](#-configuración-inicial)
- [📊 Carga de datos](#-carga-de-datos)
- [🏠 Modelo de vivienda](#-modelo-de-vivienda)
- [🔌 API del tasador](#-api-del-tasador)
- [🩺 Clasificador clínico](#-clasificador-clínico)
- [👁️ Visión por computadora](#️-visión-por-computadora)
- [🤖 Chatbot de Telegram](#-chatbot-de-telegram)
- [🔐 Variables de entorno](#-variables-de-entorno)
- [🚀 Despliegue](#-despliegue)
- [🛡️ Notas de seguridad y uso responsable](#️-notas-de-seguridad-y-uso-responsable)

## 🏗️ Arquitectura general

### 🏠 Tasador de viviendas

```text
Navegador
   ↓
Django + Bootstrap  (Railway)
   ↓ HTTP POST
FastAPI             (Railway)
   ↓
Regresión lineal / linear_model.joblib
```

### 🔬 Otros módulos

```text
Random Forest ── Streamlit
OpenCV         ── Django + cámara web
PyTelegramBot  ── Telegram
Jupyter        ── carga y exploración de datos
```

## 📁 Estructura del proyecto

```text
t3_ml/
├── .agents/
│   └── skills/
│       └── developing-with-streamlit/
│           ├── assets/
│           ├── references/
│           └── SKILL.md
├── .venv/                  # entorno virtual (ignorado por Git)
├── data_load/
│   ├── 1.load_excel.ipynb
│   ├── 2.load_csv.ipynb
│   ├── 3.load_api.ipynb
│   ├── 4.load_webscraping.ipynb
│   └── data/
│       └── dataset_ventas.xlsx
├── ml_models/
│   ├── chatbot/
│   │   └── bot.py
│   ├── computer_vision/
│   │   ├── config/
│   │   ├── rostros/
│   │   ├── faces.webp
│   │   ├── haarcascade_frontalface_default.xml
│   │   ├── main.ipynb
│   │   └── manage.py
│   ├── linear_regression/
│   │   ├── backend/
│   │   │   ├── main.py
│   │   │   ├── train.py
│   │   │   ├── Dockerfile
│   │   │   ├── requirements.txt
│   │   │   └── model/linear_model.joblib
│   │   └── frontend/
│   │       ├── config/
│   │       ├── tasador/
│   │       ├── manage.py
│   │       ├── Procfile
│   │       └── requirements.txt
│   └── random_forest/
│       ├── 1.Crear_dataset.py
│       ├── 2.Entrenar_modelo.py
│       ├── 3.Predecir_enfermedad.py
│       ├── data/dataset_medico_ampliado.csv
│       ├── models/modelo_random_forest_ampliado.pkl
│       └── requirements.txt
├── .gitignore
└── README.MD
```

## ⚙️ Requisitos

- 🐍 Python 3.12 recomendado.
- 📦 `pip` y `venv`.
- 🌐 Navegador moderno.
- 📷 Cámara web para el módulo de visión por computadora.
- 💬 Cuenta de Telegram y BotFather para el chatbot.

Cada aplicación usa su propio conjunto de dependencias. Desde la raíz del repositorio se puede crear un entorno común:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

Instala los requisitos específicos según el módulo que quieras ejecutar.

## 🔧 Configuración inicial

### 🐧 Linux o macOS

```bash
source .venv/bin/activate
```

### 🪟 Windows

```powershell
.venv\Scripts\activate
```

## 📊 Carga de datos

La carpeta `data_load` contiene cuadernos para practicar diferentes fuentes de datos:

| 📓 Cuaderno | 📋 Contenido |
|---|---|
| `1.load_excel.ipynb` | Lectura de archivos Excel con pandas. |
| `2.load_csv.ipynb` | Lectura y preparación de archivos CSV. |
| `3.load_api.ipynb` | Consulta de datos desde una API. |
| `4.load_webscraping.ipynb` | Obtención de datos desde contenido web. |

El archivo `data/dataset_ventas.xlsx` se usa como ejemplo para el proceso de carga desde Excel.

Para abrir los cuadernos:

```bash
python -m pip install jupyter pandas openpyxl requests beautifulsoup4
jupyter notebook
```

## 🏠 Modelo de vivienda

Este módulo usa una regresión lineal simple para estimar el precio de una vivienda a partir de su superficie en metros cuadrados. 📐💰

🌐 **Demo:** [frontend](https://tasador-viviendas-production-c6ae54f0.up.railway.app/) · [API](https://tasador-viviendas-production.up.railway.app/docs)

### 📦 Instalación

```bash
cd ml_models/linear_regression/backend
python -m pip install -r requirements.txt
```

### 🧠 Entrenar el modelo

```bash
python train.py
```

El resultado se guarda en:

```text
ml_models/linear_regression/backend/model/linear_model.joblib
```

### 🚀 Ejecutar la API

Desde `ml_models/linear_regression/backend`:

```bash
uvicorn main:app --reload
```

La documentación interactiva estará disponible en:

- 📖 Swagger UI: <http://127.0.0.1:8000/docs>
- 📚 ReDoc: <http://127.0.0.1:8000/redoc>

### 🖥️ Ejecutar el frontend

En una segunda terminal:

```bash
cd ml_models/linear_regression/frontend
python -m pip install -r requirements.txt
python manage.py runserver 8001
```

Abre <http://127.0.0.1:8001>.

> ℹ️ Las migraciones no son necesarias para el cálculo actual, pero puedes ejecutarlas con `python manage.py migrate` si Django las solicita al iniciar.

## 🔌 API del tasador

### `POST /predict`

Solicitud:

```json
{
  "superficie_m2": 70
}
```

Respuesta:

```json
{
  "superficie_m2": 70,
  "precio_estimado": 427555555.56,
  "fecha": "2026-12-02T01:56:23.262000"
}
```

Ejemplo con `curl` contra la API desplegada:

```bash
curl -X POST https://tasador-viviendas-production.up.railway.app/predict \
  -H "Content-Type: application/json" \
  -d '{"superficie_m2": 70}'
```

### 📋 Campos

| Campo | Tipo | Descripción |
|---|---|---|
| `superficie_m2` | número | Área construida en metros cuadrados. Debe ser mayor que cero. |
| `precio_estimado` | número | Predicción en pesos colombianos (COP). |
| `fecha` | fecha/hora | Momento en que se realizó la predicción. |

### `GET /predictions`

Devuelve el historial de predicciones realizadas durante la ejecución del servidor.

> ℹ️ El historial se conserva en memoria. Se borra cuando se reinicia la API y no representa una base de datos persistente.

## 🩺 Clasificador clínico

El módulo `random_forest` genera un dataset sintético, entrena un `RandomForestClassifier` y publica una aplicación Streamlit con una interfaz para registrar signos vitales y síntomas. 🌲🤖

🌐 **Demo:** [randomforest2.streamlit.app](https://randomforest2.streamlit.app/)

### 📦 Dependencias

Desde la raíz del proyecto:

```bash
python -m pip install -r ml_models/random_forest/requirements.txt
```

### 1️⃣ Generar el dataset

```bash
python ml_models/random_forest/1.Crear_dataset.py
```

Esto genera `ml_models/random_forest/data/dataset_medico_ampliado.csv` con cinco clases:

- ❤️ Infarto.
- 🫁 Neumonía.
- 🤧 Gripe.
- 😰 Ansiedad.
- 🦠 Gastroenteritis.

### 2️⃣ Entrenar y evaluar

```bash
python ml_models/random_forest/2.Entrenar_modelo.py
```

El script divide los datos en entrenamiento y prueba, calcula exactitud y métricas de clasificación y guarda el modelo en:

```text
ml_models/random_forest/models/modelo_random_forest_ampliado.pkl
```

### 3️⃣ ▶️ Ejecutar Streamlit

```bash
streamlit run ml_models/random_forest/3.Predecir_enfermedad.py
```

La aplicación usa las 34 variables de entrada aprendidas por el modelo y muestra probabilidades por enfermedad.

> ⚠️ Esta herramienta es un ejercicio académico y no proporciona un diagnóstico médico real. Los datos son sintéticos y las decisiones clínicas deben dejarlas profesionales de salud.

## 👁️ Visión por computadora

El módulo `computer_vision` implementa una aplicación Django que utiliza la cámara del navegador y un clasificador Haar Cascade para detectar rostros. 📷💻

🌐 **Demo:** [deteccion-rostros.vercel.app](https://deteccion-rostros.vercel.app/)

### 📦 Dependencias

```bash
python -m pip install django opencv-python numpy
```

### ▶️ Ejecutar

Desde la raíz:

```bash
cd ml_models/computer_vision
python manage.py runserver 8002
```

Abre <http://127.0.0.1:8002>. El navegador solicitará permiso para utilizar la cámara.

### 🔌 Endpoints principales

- `GET /`: página con la cámara. 📷
- `POST /detectar/`: recibe un fotograma JPEG y devuelve las coordenadas de los rostros detectados. 👤

El modelo usado es `haarcascade_frontalface_default.xml`, ubicado en la raíz de `ml_models/computer_vision`.

## 🤖 Chatbot de Telegram

El módulo `ml_models/chatbot/bot.py` crea un bot que responde a los comandos `/start` y `/help` y repite los mensajes de texto que recibe. 💬

### 📦 Instalación

```bash
python -m pip install pyTelegramBotAPI
```

### ▶️ Ejecución

```bash
python ml_models/chatbot/bot.py
```

Debes crear un bot con BotFather y configurar un token válido antes de ejecutarlo.

> 🔒 Guarda el token de Telegram en una variable de entorno y léelo desde el código, en lugar de escribirlo directamente en `bot.py`.

## 🔐 Variables de entorno

### 🖥️ Frontend Django del tasador

| Variable | Descripción | Valor local | Valor en Railway |
|---|---|---|---|
| `API_URL` | URL del endpoint `/predict` | `http://127.0.0.1:8000/predict` | `https://tasador-viviendas-production.up.railway.app/predict` |
| `SECRET_KEY` | Clave secreta de Django | Clave de desarrollo incluida en el código | Una clave larga y aleatoria |
| `DEBUG` | Activa o desactiva el modo depuración | `True` | `False` |
| `ALLOWED_HOSTS` | Hosts permitidos separados por coma | `127.0.0.1,localhost` | `tasador-viviendas-production-c6ae54f0.up.railway.app` |
| `CSRF_TRUSTED_ORIGINS` | Orígenes HTTPS aceptados | Vacío | `https://tasador-viviendas-production-c6ae54f0.up.railway.app` |

Ejemplo local:

```bash
export API_URL="http://127.0.0.1:8000/predict"
export SECRET_KEY="clave-larga-para-django"
export DEBUG="False"
export ALLOWED_HOSTS="127.0.0.1,localhost"
```

### ⚡ Backend FastAPI

El backend no requiere variables de entorno propias. Railway proporciona `PORT` automáticamente y el `Dockerfile` la usa al arrancar.

## 🚀 Despliegue

El proyecto tiene tres servicios desplegados en plataformas públicas. ☁️

| Servicio | Plataforma | Carpeta del repositorio | Método |
|---|---|---|---|
| 🌲 Random Forest | Streamlit Community Cloud | `ml_models/random_forest` | Archivo principal de Streamlit |
| ⚡ Backend FastAPI | Railway | `ml_models/linear_regression/backend` | `Dockerfile` |
| 🏠 Frontend Django | Railway | `ml_models/linear_regression/frontend` | `Procfile` + gunicorn |

### 🌲 Random Forest en Streamlit Community Cloud

🔗 [https://randomforest2.streamlit.app/](https://randomforest2.streamlit.app/)

1. 🔑 Entra a [share.streamlit.io](https://share.streamlit.io) con tu cuenta de GitHub.
2. ➕ Crea una nueva aplicación y selecciona el repositorio y la rama.
3. 📄 Indica como archivo principal `ml_models/random_forest/3.Predecir_enfermedad.py`.
4. 📦 Streamlit instalará las dependencias de `ml_models/random_forest/requirements.txt`.
5. 🚀 Pulsa **Deploy** y espera a que termine la instalación.

> ℹ️ El modelo `.pkl` y el dataset deben estar subidos al repositorio para que la aplicación funcione en la nube.

### ⚡ Backend FastAPI en Railway

🔗 API: [https://tasador-viviendas-production.up.railway.app/](https://tasador-viviendas-production.up.railway.app/)
📖 Documentación: [https://tasador-viviendas-production.up.railway.app/docs](https://tasador-viviendas-production.up.railway.app/docs)

1. 🚂 Crea un nuevo proyecto en Railway.
2. 🔗 Conecta el repositorio de GitHub.
3. 📁 Configura la raíz de servicio como `ml_models/linear_regression/backend`.
4. 🐳 Railway detectará el `Dockerfile`, que instala las dependencias, entrena el modelo y arranca `uvicorn` en el puerto asignado.
5. 🌐 Genera un dominio público en **Settings → Networking**.
6. 🧪 Prueba `/docs` en el dominio generado.

### 🏠 Frontend Django en Railway

🔗 Aplicación: [https://tasador-viviendas-production-c6ae54f0.up.railway.app/](https://tasador-viviendas-production-c6ae54f0.up.railway.app/)

1. ➕ En el mismo proyecto de Railway, crea un segundo servicio desde el mismo repositorio.
2. 📁 Configura la raíz de servicio como `ml_models/linear_regression/frontend`.
3. 🧩 Railway usará el `Procfile` (`web: gunicorn config.wsgi --bind 0.0.0.0:$PORT`) y las dependencias de `requirements.txt`.
4. 🔐 Define las variables de entorno de la [tabla anterior](#️-frontend-django-del-tasador): `API_URL`, `SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS` y `CSRF_TRUSTED_ORIGINS`.
5. 🌐 Genera un dominio público en **Settings → Networking**.
6. 🧪 Abre el dominio, ingresa una superficie y verifica que se muestre el precio estimado.

> ⚠️ Si Django muestra un error `DisallowedHost` o `403 CSRF`, revisa que el dominio generado coincida con `ALLOWED_HOSTS` y `CSRF_TRUSTED_ORIGINS` (este último con `https://`).

> 🔄 Si cambias el dominio del backend, actualiza `API_URL` en el frontend.

## 🛡️ Notas de seguridad y uso responsable

- 🔒 No subas tokens, claves ni archivos `.env` al repositorio. El `.gitignore` ya excluye `.env`.
- 🔑 En producción usa un `SECRET_KEY` propio y `DEBUG=False`.
- 🩺 El clasificador clínico usa datos sintéticos y es solo un ejercicio académico; no sustituye a un profesional de la salud.
- 📷 El módulo de visión por computadora procesa imágenes de la cámara; utilízalo únicamente con el consentimiento de las personas que aparecen.
- 🧪 El historial de la API del tasador se guarda en memoria y no es apto para almacenar datos reales.