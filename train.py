from ultralytics import YOLO

model = YOLO("yolov8n.pt")

model.train(
    data="data.yaml",
    epochs=30,
    imgsz=640,
    batch=2,
    name="calculadora_muneco_model"
)

print("Entrenamiento finalizado")
print("Modelo guardado en: runs/detect/calculadora_muneco_model/weights/best.pt")