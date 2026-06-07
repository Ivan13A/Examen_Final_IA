from flask import Flask, request, render_template
from ultralytics import YOLO
import cv2
import os
import uuid

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
RESULT_FOLDER = "static/results"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESULT_FOLDER, exist_ok=True)

model = YOLO("runs/detect/calculadora_muneco_model/weights/best.pt")

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    if "image" not in request.files:
        return render_template("index.html", error="No se subió ninguna imagen.")

    file = request.files["image"]
    
    filename = f"{uuid.uuid4().hex}_{file.filename}"
    input_path = os.path.join(UPLOAD_FOLDER, filename)
    file.save(input_path)

    results = model(input_path)
    result = results[0]

    annotated = result.plot()
    result_filename = f"result_{filename}"
    result_path = os.path.join(RESULT_FOLDER, result_filename)
    cv2.imwrite(result_path, annotated)

    detections = []
    for box in result.boxes:
        cls_id = int(box.cls[0])
        label = model.names[cls_id]
        conf = float(box.conf[0]) * 100
        detections.append({"label": label, "confidence": round(conf, 1)})

    return render_template(
        "index.html",
        result_image=result_filename,
        detections=detections,
        total=len(detections)
    )

if __name__ == "__main__":
    app.run(debug=True)