from ultralytics import YOLO
import cv2

# Cargar el modelo entrenado
model = YOLO("runs/detect/calculadora_muneco_model/weights/best.pt")

# Abrir la cámara (0 = cámara principal)
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("No se pudo abrir la cámara")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        print("Error leyendo la cámara")
        break

    # Correr el modelo sobre el frame con confianza mínima de 50%
    results = model(frame, conf=0.5)

    # Dibujar las detecciones sobre el frame
    annotated_frame = results[0].plot()

    # Mostrar la ventana
    cv2.imshow("Deteccion en Tiempo Real", annotated_frame)

    # Presiona 'q' para salir
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()