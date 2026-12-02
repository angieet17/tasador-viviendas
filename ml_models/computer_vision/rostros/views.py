import cv2
import numpy as np
from django.conf import settings
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST

# El modelo se carga una sola vez, al arrancar el servidor (no en cada petición)
CASCADE_PATH = settings.BASE_DIR / "haarcascade_frontalface_default.xml"
face_cascade = cv2.CascadeClassifier(str(CASCADE_PATH))


def index(request):
    """Muestra la página con la cámara."""
    return render(request, "rostros/index.html")


@require_POST
def detectar(request):
    """Recibe un fotograma (JPEG), detecta rostros y devuelve sus posiciones."""
    archivo = request.FILES.get("frame")
    if archivo is None:
        return JsonResponse({"error": "Falta el fotograma"}, status=400)

    # Bytes del archivo -> arreglo de NumPy -> imagen de OpenCV
    datos = np.frombuffer(archivo.read(), dtype=np.uint8)
    imagen = cv2.imdecode(datos, cv2.IMREAD_COLOR)
    if imagen is None:
        return JsonResponse({"error": "Imagen inválida"}, status=400)

    gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)
    rostros = face_cascade.detectMultiScale(
        gris, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30)
    )

    return JsonResponse({
        "rostros": [
            {"x": int(x), "y": int(y), "w": int(w), "h": int(h)}
            for (x, y, w, h) in rostros
        ]
    })