from pathlib import Path

import cv2
import mediapipe as mp
import numpy as np
import math
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

opciones_base = python.BaseOptions(model_asset_path=str(Path(__file__).resolve().parent / "hand_landmarker.task"))
opciones = vision.HandLandmarkerOptions(
    base_options=opciones_base,
    num_hands=1
)
detector = vision.HandLandmarker.create_from_options(opciones)

camara = cv2.VideoCapture(0)
lienzo = None
x_anterior = None
y_anterior = None
y_coordenadas = []
x_coordenadas = []

while True:


    ret, frame = camara.read()


    if not ret:
        break
    frame = cv2.flip(frame, 1)


    alto, ancho, canales = frame.shape
    if lienzo is None or lienzo.shape != frame.shape:
        lienzo = np.zeros_like(frame)

    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    imagen_mp = mp.Image(image_format=mp.ImageFormat.SRGB, data=frame_rgb)
    resultados = detector.detect(imagen_mp)

    if resultados.hand_landmarks:

        puntos_mano = resultados.hand_landmarks[0]
        dedo_indice = puntos_mano[8]
        dedo_medio = puntos_mano[12]
        dedo_gordo = puntos_mano[4]


        x = int(dedo_indice.x * ancho)
        y = int(dedo_indice.y * alto)
        x_medio = int(dedo_medio.x * ancho)
        y_medio = int(dedo_medio.y * alto)
        x_gordo = int(dedo_gordo.x * ancho)
        y_gordo = int(dedo_gordo.y * alto)


        y_coordenadas.append(y)
        x_coordenadas.append(x)


        if len(y_coordenadas) > 3:
            y_coordenadas.pop(0)
            x_coordenadas.pop(0)


        y_suavidad = int(sum(y_coordenadas) / len(y_coordenadas))
        x_suavidad = int(sum(x_coordenadas) / len(x_coordenadas))


        dif_x = x_medio - x
        dif_y = y_medio - y
        dif_x_gordo = x_gordo - x
        dif_y_gordo = y_gordo - y


        distancia = math.sqrt((dif_x ** 2) + (dif_y ** 2))

        distancia_gordo = math.sqrt((dif_x_gordo ** 2) + (dif_y_gordo ** 2))


        if distancia_gordo < 40:
            if x_anterior is not None and y_anterior is not None:
                cv2.line(lienzo, (x_anterior, y_anterior), (x_suavidad, y_suavidad), (0, 255, 0), 5)
                x_anterior = x_suavidad
                y_anterior = y_suavidad
            else:
                x_anterior = x_suavidad
                y_anterior = y_suavidad
        elif distancia < 40:
            cv2.circle(lienzo, (x, y), 25, (0, 0, 0), -1)
        else:
            x_anterior = None
            y_anterior = None


    frame_combinado = cv2.add(frame, lienzo)
    cv2.imshow("Pizarron Digital", frame_combinado)


    if cv2.waitKey(1) == 27:
        break

camara.release()
cv2.destroyAllWindows()
