import joblib
from pathlib import Path
import numpy as np
#import  matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

#Predecir precios de viviendas segun la superficie en m2

#DATOS DE ENTRENAMIENTO X y Y
x = np.array([[70], [80], [90], [100], [110], [120], [130], [140], [150]]) #metros cuadrados de superficie
y = np.array([420000000, 800000000, 900000000,          1500000000, 1800000000,
              2100000000, 2400000000, 2700000000, 3000000000])

model = LinearRegression()
model.fit(x,y)#PREDICCIONES DE PRUEBAS

# y_pred = model.predict(x)#IMPRIMIR LOS COEFICIENTES DEL MODELO
# print("Coeficiente de regresión:", model.coef_)
# print("Termino independiente:", model.intercept_)#Graficar datos reales
# plt.scatter(x, y, color='blue', label='Datos reales')#Graficar la linea de regresion
# plt.plot(x,y, color='blue', label='linea de regresion')

# #Agregar etiquetas y titulo
# plt.xlabel('Superficie (m2)')
# plt.ylabel('Precio (cop)')
# plt.title('Regresión Lineal')
# plt.legend()
# plt.grid(True)

# #Mostrar la grafica
# plt.show()

#GUARDAD (SERIALIZAR) EL MODELO ENTRENADO EN UN ARCHIVO
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model/linear_model.joblib"

joblib.dump(model, MODEL_PATH)