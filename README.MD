# Tasador de Viviendas y Laboratorio de Machine Learning

Repositorio educativo para aprender y aplicar técnicas de carga de datos, aprendizaje automático, APIs y aplicaciones web con Python.

El proyecto contiene varios módulos independientes:

- Tasador de viviendas con Django y FastAPI.
- Clasificación clínica generada con Random Forest y una interfaz Streamlit.
- Detección de rostros en tiempo real con OpenCV y Django.
- Chatbot básico para Telegram.
- Cuadernos de ejemplo para cargar datos desde archivos, APIs y sitios web.

## Contenido

- [Arquitectura general](#arquitectura-general)
- [Estructura del proyecto](#estructura-del-proyecto)
- [Requisitos](#requisitos)
- [Configuración inicial](#configuración-inicial)
- [Carga de datos](#carga-de-datos)
- [Modelo de vivienda](#modelo-de-vivienda)
- [Clasificador clínico](#clasificador-clínico)
- [Visión por computadora](#visión-por-computadora)
- [Chatbot de Telegram](#chatbot-de-telegram)
- [API del tasador](#api-del-tasador)
- [Variables de entorno](#variables-de-entorno)
- [Despliegue](#despliegue)
- [Notas de seguridad y uso responsable](#notas-de-seguridad-y-uso-responsable)

## Arquitectura general

### Tasador de viviendas

```text
Navegador
    ↓
Django + Bootstrap
    ↓ HTTP POST
FastAPI
    ↓
Regresión lineal / linear_model.joblib
```

### Otros módulos

```text
Random Forest ── Streamlit
OpenCV         ── Django + cámara web
PyTelegramBot  ── Telegram
Jupyter        ── carga y exploración de datos
```

## Estructura del proyecto

```text
t3_ml/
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
│   │   └── main.ipynb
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

## Requisitos

- Python 3.12 recomendado.
- `pip` y `venv`.
- Navegador moderno.
- Cámara web para el módulo de visión por computadora.
- Cuenta de Telegram y BotFather para el chatbot.

Cada aplicación usa su propio conjunto de dependencias. Desde la raíz del repositorio se puede crear un entorno común:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

Instala los requisitos específicos según el módulo que quieras ejecutar.

## Configuración inicial

En Linux o macOS:

```bash
source .venv/bin/activate
```

En Windows:

```powershell
.venv\Scripts\activate
```

## Carga de datos

La carpeta `data_load` contiene cuadernos para practicar diferentes fuentes de datos:

| Cuaderno | Contenido |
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

## Modelo de vivienda

Este módulo usa una regresión lineal simple para estimar el precio de una vivienda a partir de su superficie en metros cuadrados.

### Instalación

```bash
cd ml_models/linear_regression/backend
python -m pip install -r requirements.txt
```

### Entrenar el modelo

```bash
python train.py
```

El resultado se guarda en:

```text
ml_models/linear_regression/backend/model/linear_model.joblib
```

### Ejecutar la API

Desde `ml_models/linear_regression/backend`:

```bash
uvicorn main:app --reload
```

La documentación interactiva estará disponible en:

- Swagger UI: <http://127.0.0.1:8000/docs>
- ReDoc: <http://127.0.0.1:8000/redoc>

### Ejecutar el frontend

En una segunda terminal:

```bash
cd ml_models/linear_regression/frontend
python -m pip install -r requirements.txt
python manage.py runserver 8001
```

Abre <http://127.0.0.1:8001>.

> Las migraciones no son necesarias para el cálculo actual, pero puedes ejecutarlas con `python manage.py migrate` si Django las solicita al iniciar.

## Clasificador clínico

El módulo `random_forest` genera un dataset sintético, entrena un `RandomForestClassifier` y publica una aplicación Streamlit con una interfaz para registrar signos vitales y síntomas.

### Dependencias

Desde la raíz del proyecto:

```bash
python -m pip install -r ml_models/random_forest/requirements.txt
```

### 1. Generar el dataset

```bash
python ml_models/random_forest/1.Crear_dataset.py
```

Esto genera `ml_models/random_forest/data/dataset_medico_ampliado.csv` con cinco clases:

- Infarto.
- Neumonía.
- Gripe.
- Ansiedad.
- Gastroenteritis.

### 2. Entrenar y evaluar

```bash
python ml_models/random_forest/2.Entrenar_modelo.py
```

El script divide los datos en entrenamiento y prueba, calcula exactitud y métricas de clasificación y guarda el modelo en:

```text
ml_models/random_forest/models/modelo_random_forest_ampliado.pkl
```

### 3. Ejecutar Streamlit

```bash
streamlit run ml_models/random_forest/3.Predecir_enfermedad.py
```

La aplicación usa las 34 variables de entrada aprendidas por el modelo y muestra probabilidades por enfermedad.

> Esta herramienta es un ejercicio académico y no proporciona un diagnóstico médico real. Los datos son sintéticos y las decisiones clínicas deben dejarlas profesionales de salud.

## Visión por computadora

El módulo `computer_vision` implementa una aplicación Django que utiliza la cámara del navegador y un clasificador Haar Cascade para detectar rostros.

### Dependencias

```bash
python -m pip install django opencv-python numpy
```

### Ejecutar

Desde la raíz:

```bash
cd ml_models/computer_vision
python manage.py runserver 8002
```

Abre <http://127.0.0.1:8002>. El navegador solicitará permiso para utilizar la cámara.

Endpoints principales:

- `GET /`: página con la cámara.
- `POST /detectar/`: recibe un fotograma JPEG y devuelve las coordenadas de los rostros detectados.

El modelo usado es `haarcascade_frontalface_default.xml`, ubicado dentro de la aplicación.

## Chatbot de Telegram

El módulo `ml_models/chatbot/bot.py` crea un bot que responde al comando `/start` y repite los mensajes de texto que recibe.

### Instalación

```bash
python -m pip install pyTelegramBotAPI
```

### Ejecución

```bash
python ml_models/chatbot/bot.py
```

Debes crear un bot con BotFather y configurar un token válido antes de ejecutarlo.

## API del tasador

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

Campos:

| Campo | Tipo | Descripción |
|---|---|---|
| `superficie_m2` | número | Área construida en metros cuadrados. Debe ser mayor que cero. |
| `precio_estimado` | número | Predicción en pesos colombianos (COP). |
| `fecha` | fecha/hora | Momento en que se realizó la predicción. |

### `GET /predictions`

Devuelve el historial de predicciones realizadas durante la ejecución del servidor.

> El historial se conserva en memoria. Se borra cuando se reinicia la API y no representa una base de datos persistente.

## Variables de entorno

### Frontend Django del tasador

| Variable | Descripción | Valor local |
|---|---|---|
| `API_URL` | URL del endpoint `/predict` | `http://127.0.0.1:8000/predict` |
| `SECRET_KEY` | Clave secreta de Django | Clave de desarrollo incluida en el código |
| `DEBUG` | Activa o desactiva el modo depuración | `True` |
| `ALLOWED_HOSTS` | Hosts permitidos separados por coma | `127.0.0.1,localhost` |
| `CSRF_TRUSTED_ORIGINS` | Orígenes HTTPS aceptados | Vacío |

Ejemplo:

```bash
export API_URL="http://127.0.0.1:8000/predict"
export SECRET_KEY="clave-larga-para-django"
export DEBUG="False"
export ALLOWED_HOSTS="127.0.0.1,localhost"
```

Para el chatbot, se recomienda almacenar el token de Telegram en una variable de entorno y leerla desde el proceso en lugar de escribirla directamente en el código.

## Despliegue

### Backend FastAPI en Railway

1. Crea un nuevo proyecto en Railway.
2. Conecta el repositorio de GitHub.
3. Configura la raíz de servicio como `ml_models/linear_regression/backend`.
4. Railway detectará el `Dockerfile`.
5. Genera un dominio público.
6. Prueba `/docs` en el dominio generado.

### Frontend Django en Railway

1. Crea un segundo servicio desde el mismo repositorio.
2. Configura la raíz como `ml_models/linear_regression/frontend`.
3. Configura estas variables:

```text
API_URL=https://TU-BACKEND.railway.app/predict
SECRET_KEY=una-clave-larga-y-aleatoria
DEBUG=False
ALLOWED_HOSTS=.up.railway.app
CSRF_TRUSTED_ORIGINS=https://*.up.railway.app
```

4. Despliega el servicio y genera su dominio público.

El módulo Django utiliza `Procfile` y `gunicorn` para el arranque en producción.

## Tecnologías

| Área | Tecnologías |
|---|---|
| Lenguaje | Python 3.12 |
| Datos | pandas, NumPy, Jupyter |
| Machine Learning | scikit-learn, joblib |
| API | FastAPI, Pydantic, Uvicorn |
| Frontend web | Django, Bootstrap, Requests |
| Interfaz analítica | Streamlit, Plotly |
| Visión | OpenCV |
| Chatbot | pyTelegramBotAPI |
| Producción | Gunicorn, Docker, Railway |

## Nota sobre el modelo de viviendas

La regresión lineal fue entrenada con una pequeña muestra educativa. Por ello, sus resultados pueden ser poco realistas y no deben utilizarse como tasación comercial.

El modelo implementa la forma general:

```text
precio = coeficiente × superficie + intercepto
```

## Notas de seguridad y uso responsable

- Los datos médicos usados son sintéticos. No los uses para tomar decisiones clínicas reales.
- Rota inmediatamente cualquier token, clave o credencial que haya sido publicada en el repositorio o compartida anteriormente.
- No subas archivos `.env`, contraseñas, claves privadas ni tokens al control de versiones.
- Usa credenciales diferentes para desarrollo y producción.
- El backend de predicciones no tiene autenticación; agrega autorización antes de exponerlo públicamente si se utiliza fuera de un entorno educativo.

## Autor

- GitHub: <https://github.com/angieet17>

Proyecto desarrollado con fines académicos para el aprendizaje de desarrollo de software y Machine Learning.
