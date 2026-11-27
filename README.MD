# 🏠 Tasador de Viviendas

Aplicación web que estima el **precio de una vivienda en pesos colombianos (COP 🇨🇴)** a partir de su área en metros cuadrados. Un modelo de regresión lineal entrenado con scikit-learn se expone mediante una API (FastAPI), y una interfaz web (Django + Bootstrap) permite consultarlo desde una tarjeta.

---

## 🧩 Arquitectura

```
🌐 Navegador → 🖥️ Frontend Django (Bootstrap) → ⚙️ Backend FastAPI → 🤖 Modelo (.joblib)
```

- ⚙️ **Backend (FastAPI):** carga el modelo y expone `POST /predict` y `GET /predictions`.
- 🖥️ **Frontend (Django):** muestra el formulario, consulta la API con `requests` y presenta el resultado formateado.

---

## 📁 Estructura del proyecto

```
t3_ml/
├── 📄 .gitignore
├── 📄 README.md
│
├── 📂 data_load/
│   ├── 📓 1.load_excel.ipynb
│   ├── 📓 2.load_csv.ipynb
│   ├── 📓 3.load_api.ipynb
│   ├── 📓 4.load_webscraping.ipynb
│   └── 📂 data/
│       └── 📊 dataset_ventas.xlsx
│
└── 📂 ml_models/
    ├── 📂 chatbot/
    ├── 📂 computer_vision/
    ├── 📂 random_forest/
    └── 📂 linear_regression/
        │
        ├── 📂 backend/                  ⚙️ API + modelo
        │   ├── 🐳 Dockerfile
        │   ├── 🐍 main.py               # API FastAPI
        │   ├── 🐍 train.py              # Entrena y guarda el modelo
        │   ├── 📄 requirements.txt
        │   └── 📂 model/
        │       └── 🤖 linear_model.joblib
        │
        └── 📂 frontend/                 🖥️ Interfaz web
            ├── 🐍 manage.py             # Comando principal de Django
            ├── 📄 requirements.txt
            ├── 📄 Procfile              # Arranque en Railway (gunicorn)
            │
            ├── 📂 config/               # Configuración del proyecto
            │   ├── 🐍 __init__.py
            │   ├── 🐍 asgi.py
            │   ├── 🐍 settings.py       # Variables de entorno, apps, etc.
            │   ├── 🐍 urls.py           # URLs principales
            │   └── 🐍 wsgi.py           # Punto de entrada de gunicorn
            │
            └── 📂 tasador/              # App de la tarjeta
                ├── 🐍 __init__.py
                ├── 🐍 admin.py
                ├── 🐍 apps.py
                ├── 🐍 models.py
                ├── 🐍 tests.py
                ├── 🐍 urls.py           # URLs de la app
                ├── 🐍 views.py          # Lógica: llama a la API y formatea el precio
                ├── 📂 migrations/
                │   └── 🐍 __init__.py
                └── 📂 templates/
                    └── 📂 tasador/
                        └── 🌐 index.html  # Tarjeta con Bootstrap
```

> 📝 Las carpetas `.venv/`, `venv/`, `__pycache__/` y el archivo `db.sqlite3` no se suben a GitHub porque están en el `.gitignore`. Git tampoco sube carpetas vacías (`chatbot`, `computer_vision`, `random_forest`) hasta que tengan archivos.

---

## 🛠️ Tecnologías

| Área | Herramientas |
|---|---|
| 🐍 Lenguaje | Python 3.12 |
| ⚙️ Backend | FastAPI, Uvicorn, scikit-learn, joblib, NumPy |
| 🖥️ Frontend | Django, Gunicorn, Requests, Bootstrap 5 |
| 🚀 Despliegue | Docker, Railway, GitHub |

---

## 💻 Ejecutar en local

Se necesitan **dos terminales**, una por servicio.

### 1️⃣ Backend (puerto 8000)

```bash
cd ml_models/linear_regression/backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python train.py                 # genera model/linear_model.joblib
uvicorn main:app --reload
```

📚 Documentación interactiva: http://127.0.0.1:8000/docs

### 2️⃣ Frontend (puerto 8001)

```bash
cd ml_models/linear_regression/frontend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py runserver 8001
```

🌐 Abrir: http://127.0.0.1:8001

---

## 🔌 API

### `POST /predict`

📤 Solicitud:

```json
{ "superficie_m2": 70 }
```

📥 Respuesta:

```json
{ "superficie_m2": 70, "precio_estimado": 427555555.56 }
```

### `GET /predictions`

📜 Devuelve el historial de predicciones realizadas (se guarda en memoria y se borra al reiniciar el servidor).

---

## 🔐 Variables de entorno (frontend)

| Variable | Descripción | Valor local por defecto |
|---|---|---|
| 🔗 `API_URL` | URL del endpoint `/predict` del backend | `http://127.0.0.1:8000/predict` |
| 🔑 `SECRET_KEY` | Clave secreta de Django | `clave-solo-para-desarrollo` |
| 🐞 `DEBUG` | Modo depuración (`False` en producción) | `True` |
| 🏷️ `ALLOWED_HOSTS` | Dominios permitidos, separados por coma | `127.0.0.1,localhost` |
| 🛡️ `CSRF_TRUSTED_ORIGINS` | Orígenes https permitidos para formularios | vacío |

---

## 🚀 Despliegue en Railway

El proyecto se despliega como **dos servicios** desde el mismo repositorio de GitHub.

### ⚙️ Backend

1. New Project → Deploy from GitHub repo.
2. Settings → Root Directory: `/ml_models/linear_regression/backend`
3. Settings → Networking → Generate Domain.
4. ✅ Probar `https://TU-BACKEND/docs`.

### 🖥️ Frontend

1. En el mismo proyecto: New → GitHub Repo.
2. Settings → Root Directory: `/ml_models/linear_regression/frontend`
3. Variables:
   ```
   API_URL=https://URL-DEL-BACKEND/predict
   SECRET_KEY=una-clave-larga-y-aleatoria
   DEBUG=False
   ALLOWED_HOSTS=.up.railway.app
   CSRF_TRUSTED_ORIGINS=https://*.up.railway.app
   ```
4. Aplicar los cambios con **Deploy** y generar el dominio.

🔗 **App en línea:** https://tasador-viviendas-production-c6ae54f0.up.railway.app

---

## 📈 Sobre el modelo

Regresión lineal simple: `precio = pendiente × m² + intercepto`, entrenada con datos de ejemplo de superficie y precio. Al ser una recta, las predicciones no coinciden exactamente con los datos de entrenamiento: es una **aproximación**. Proyecto con fines educativos 🎓.

---

## 👩‍💻 Autor

**Tu Nombre Completo**
🎓 Estudiante de Analisis y Desarrollo de Software, Sena


- 🐙 GitHub: [@angieet17](https://github.com/angieet17)
- 📧 Correo: angiejohana8614@ejemplo.com

---

<p align="center">Hecho con ❤️ usando Python, FastAPI y Django</p>