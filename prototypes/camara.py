from pathlib import Path

import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

opciones_base = python.BaseOptions(model_asset_path=str(Path(__file__).resolve().parent.parent / "hand_landmarker.task"))
opciones = vision.HandLandmarkerOptions(
    base_options=opciones_base,
    num_hands=1
)
detector = vision.HandLandmarker.create_from_options(opciones)

camara = cv2.VideoCapture(0)

while True:


    ret, frame = camara.read()

    if not ret:
        break
    frame = cv2.flip(frame, 1)


    alto, ancho, canales = frame.shape

    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    imagen_mp = mp.Image(image_format=mp.ImageFormat.SRGB, data=frame_rgb)
    resultados = detector.detect(imagen_mp)

    posiciones = []
    conexiones = [
    [0, 1],
    [1, 2],
    [2, 3],
    [3, 4],

    [5, 6],
    [6, 7],
    [7, 8],

    [9, 10],
    [10, 11],
    [11, 12],

    [13, 14],
    [14, 15],
    [15, 16],

    [17, 18],
    [18, 19],
    [19, 20],

    [0, 5],
    [5, 9],
    [9, 13],
    [13, 17],
    [17, 0]
]

    dedos=[
    ["INDICE", 8, 6],
    ["MEDIO", 12, 10],
    ["ANULAR", 16, 14],
    ["MENIQUE", 20, 18]
    ]

    if resultados.hand_landmarks:
        mano = resultados.hand_landmarks[0]
        dedo_indice = mano[8]

        for i, punto in enumerate(mano):
                x = int(punto.x * ancho)
                y = int(punto.y * alto)

                posiciones.append([x, y])
                cv2.circle(frame, (x, y), 5, (0, 255, 0),  -1)

                cv2.putText(frame, str(i), (x, y), cv2.FONT_HERSHEY_SIMPLEX, 0.5,(0, 0, 250), 1)

        for conexion in conexiones:
            inicio = conexion[0]
            fin = conexion[1]

            cv2.line(frame, posiciones[inicio], posiciones[fin], (255, 0, 0), 2)



        for dedo in dedos:
            nombre = dedo[0]
            punta = dedo[1]
            articulacion = dedo[2]
            if posiciones[punta][1] < posiciones[articulacion][1]:
                cv2.putText(
                frame,
                nombre + " LEVANTADO",
                (20, 40 + dedos.index(dedo) * 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (255, 255, 255),
                2
                )


    cv2.imshow("Camara", frame)

    if cv2.waitKey(1) == 27:
        break

camara.release()
cv2.destroyAllWindows()
