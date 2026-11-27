import os
import requests
from django.shortcuts import render

API_URL = os.environ.get("API_URL", "http://127.0.0.1:8000/predict")
# Create your views here.

def formatear_cop(valor):
    """Convierte 427555555.56 en '$427,555,555.56 COP'."""
    return f"${valor:,.2f} COP"

def index(request):
    contexto = {}

    if request.method == "POST":
        area = request.POST.get("area")

        try:
            respuesta = requests.post(
                API_URL,
                json={"superficie_m2": float(area)},
                timeout=5,
            )
            respuesta.raise_for_status()
            datos = respuesta.json()

            contexto["resultado"] = {
                "area": datos["superficie_m2"],
                "precio": formatear_cop(datos["precio_estimado"]),
            }
        except (requests.RequestException, ValueError, KeyError):
            contexto["error"] = "No se pudo calcular el precio. Verifica que la API esté activa."

    return render(request, "tasador/index.html", contexto)