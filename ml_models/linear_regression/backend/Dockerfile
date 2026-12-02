# Imagen base: Linux liviano con Python 3.12 ya instalado
FROM python:3.12-slim

# Carpeta de trabajo dentro del contenedor; los siguientes comandos se ejecutan aquí
WORKDIR /app

# Se copia primero solo la lista de librerías.
# Así Docker reutiliza la capa de instalación si solo cambias el código.
COPY requirements.txt .

# Instala las librerías; --no-cache-dir evita guardar archivos temporales (imagen más liviana)
RUN pip install --no-cache-dir -r requirements.txt

# Copia el resto del backend: main.py y model/linear_model.joblib
COPY . .

# Entrena el modelo al construir la imagen y lo guarda en model/
RUN python train.py
# Comando de arranque:
# --host 0.0.0.0 -> acepta conexiones desde fuera del contenedor (necesario en Railway)
# ${PORT:-8000}  -> usa el puerto que Railway asigna, o 8000 si no existe (en tu PC)
CMD ["sh", "-c", "uvicorn main:app --host 0.0.0.0 --port ${PORT:-8000}"]