# Detector de Objetos con YOLOv8
**Examen Final – Inteligencia Artificial**  
Universidad Francisco de Paula Santander Seccional Ocaña
Estudiante: Ivan Antonio Amaya Bermudez

---

## Descripción del Proyecto

Este proyecto fue desarrollado como examen final de la materia de Inteligencia Artificial 
de la Universidad Francisco de Paula Santander. Consiste en un sistema de visión por 
computadora capaz de detectar y clasificar objetos en imágenes utilizando el modelo 
YOLOv8, entrenado desde cero con un dataset propio recolectado y etiquetado manualmente.

El sistema identifica dos categorías de objetos: **calculadoras** y **muñecos tejidos**. 
Para su construcción se siguió el proceso completo de desarrollo de un modelo de detección 
de objetos: recolección de imágenes, etiquetado en Roboflow, entrenamiento del modelo, 
evaluación de métricas y despliegue en dos modalidades de aplicación.

La primera modalidad es una **aplicación web desarrollada con Flask** que permite al 
usuario subir una imagen desde cualquier dispositivo, procesarla con el modelo entrenado 
y visualizar los resultados con los bounding boxes dibujados sobre los objetos detectados, 
junto con el nombre de la clase y el porcentaje de confianza de cada detección.

La segunda modalidad es una **aplicación de detección en tiempo real con OpenCV** que 
accede a la cámara del computador y analiza cada frame del video en vivo, detectando 
y marcando los objetos instantáneamente sin necesidad de subir ninguna imagen.
---

## Categorías Detectadas
| ID | Clase | Descripción |
|----|-------|-------------|
| 0 | `calculadora` | Calculadora científica|
| 1 | `muneco_tejido` | Muñeco tejido o crochet |

---

## Estructura del Proyecto
ExamenFinal/
├── app.py                  # Aplicación web Flask
├── camara.py               # Detección en tiempo real
├── train.py                # Script de entrenamiento
├── requirements.txt        # Dependencias del proyecto
├── data.yaml               # Configuración del dataset
├── yolov8n.pt              # Modelo base preentrenado
├── README.md               # Documentación del proyecto
├── README.dataset.txt      # Info del dataset de Roboflow
├── README.roboflow.txt     # Info de exportación Roboflow
├── train/                  # Imágenes de entrenamiento
│   ├── images/
│   └── labels/
├── valid/                  # Imágenes de validación
│   ├── images/
│   └── labels/
├── test/                   # Imágenes de prueba
│   ├── images/
│   └── labels/
├── venv/                   # Entorno virtual de Python
├── capturas/               # Capturas de pantalla del proyecto
├── templates/
│   └── index.html          # Interfaz web
├── static/
│   ├── uploads/            # Imágenes subidas por el usuario
│   └── results/            # Imágenes con detecciones
└── runs/
    └── detect/
        └── calculadora_muneco_model/
            └── weights/
                └── best.pt # Modelo entrenado final



---

## Instrucciones de Ejecución

### 1. Crear entorno virtual
```bash
python -m venv venv
venv\Scripts\activate
```

### 2. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 3. Ejecutar la aplicación web
```bash
python app.py
```
Abrir en el navegador: `http://127.0.0.1:5000`

### 4. Ejecutar detección en tiempo real (opcional)
```bash
python camara.py
```
---

## Detección en Tiempo Real

Se implementó un segundo script `camara.py` que accede 
a la cámara del computador y detecta los objetos en tiempo real usando 
OpenCV. El modelo analiza cada frame del video y dibuja los bounding 
boxes sobre los objetos detectados instantáneamente.

### ¿Cómo funciona?
1. OpenCV captura cada frame de la cámara
2. El frame se pasa al modelo YOLOv8
3. El modelo detecta los objetos y devuelve las coordenadas del bounding box
4. OpenCV dibuja el rectángulo y la etiqueta sobre el frame
5. Se muestra la ventana en tiempo real
6. Presiona `q` para salir

### Observaciones
Durante las pruebas el modelo detectó correctamente las calculadoras 
y muñecos tejidos en tiempo real. Se observó que objetos con forma 
rectangular similar a la calculadora, como un celular, pueden ser 
detectados ocasionalmente como calculadora. Esto se debe a la similitud 
de formas y se puede mejorar aumentando el dataset con más imágenes variadas.

### Captura de detección en tiempo real
![Camara](capturas/camara1.png)
![Camara](capturas/camara2.png)
---

## Capturas del Entrenamiento

### Progreso de épocas
![Epocas1](capturas/epocas1.png)
![Epocas2](capturas/epocas2.png)
![Epocas3](capturas/epocas3.png)
![Epocas4](capturas/epocas4.png)
![Epocas5](capturas/epocas5.png)

### Curvas de resultados

![Results](capturas/results.png)

### Matriz de confusión

![Confusion Matrix](capturas/confusion_matrix.png)

### Curva de Precisión

![Precision](capturas/BoxP_curve.png)

### Curva de Recall

![Recall](capturas/BoxR_curve.png)


---

## Parámetros de Entrenamiento
| Parámetro | Valor | Descripción |
|-----------|-------|-------------|
| `model` | `yolov8n.pt` | Modelo base nano preentrenado |
| `epochs` | `30` | Ciclos completos sobre el dataset |
| `imgsz` | `640` | Tamaño de imagen de entrada en píxeles |
| `batch` | `2` | Imágenes procesadas por lote |
| `conf` | `0.5` | Confianza mínima para aceptar una detección |

---

## Métricas Obtenidas
| Métrica | General | Calculadora | Muñeco Tejido |
|---------|---------|-------------|---------------|
| **Precision** | 0.942 | 0.927 | 0.956 |
| **Recall** | 0.780 | 0.852 | 0.707 |
| **mAP@50** | 0.819 | 0.896 | 0.741 |
| **mAP@50-95** | 0.674 | 0.878 | 0.470 |

### Captura de métricas finales

![Metricas](capturas/metricas.png)

### Detección en la app web
![App Flask 1](capturas/app_flask1.png)
![App Flask 2](capturas/app_flask2.png)

---

## Explicación de Métricas

**Precision (Precisión)**  
Indica qué porcentaje de las detecciones del modelo fueron correctas.

| Clase | Precision | Interpretación |
|-------|-----------|----------------|
| Calculadora | 0.927 | El 92.7% de las veces que el modelo dijo "calculadora", realmente era una calculadora |
| Muñeco Tejido | 0.956 | El 95.6% de las veces que el modelo dijo "muñeco tejido", realmente era un muñeco tejido |
| **General** | **0.942** | En promedio el modelo es muy preciso, casi no genera falsas alarmas |

En las pruebas esto significa que cuando el modelo detecte un objeto, es muy probable que sea correcto. El muñeco tejido tiene mejor precisión que la calculadora, posiblemente porque su forma y textura son más únicas y difíciles de confundir con otros objetos.

---

**Recall (Exhaustividad)**  
Indica qué porcentaje de los objetos reales en la imagen fueron encontrados por el modelo.

| Clase | Recall | Interpretación |
|-------|--------|----------------|
| Calculadora | 0.852 | El modelo encuentra el 85.2% de las calculadoras presentes en la imagen |
| Muñeco Tejido | 0.707 | El modelo encuentra el 70.7% de los muñecos tejidos presentes |
| **General** | **0.780** | En promedio encuentra el 78% de los objetos |

El muñeco tejido tiene un Recall más bajo (0.707) que la calculadora (0.852). Esto significa que en las pruebas el modelo puede pasar por alto algunos muñecos, especialmente si están en ángulos poco comunes, con mala iluminación o parcialmente ocultos. Esto se debe a que el muñeco tiene formas más irregulares y variables que una calculadora.

---

**mAP@50**  
Precisión promedio considerando una detección correcta si el bounding box se superpone al menos un 50% con el objeto real.

| Clase | mAP@50 | Interpretación |
|-------|--------|----------------|
| Calculadora | 0.896 | Excelente — el modelo ubica muy bien la calculadora |
| Muñeco Tejido | 0.741 | Bueno — ubica bien el muñeco pero con menos precisión |
| **General** | **0.819** | El modelo en general detecta y ubica bien los objetos |

La calculadora tiene mejor mAP@50 porque su forma rectangular es más predecible y fácil de encuadrar. El muñeco tejido al tener formas irregulares hace que el bounding box no siempre quede perfectamente ajustado.

---

**mAP@50-95**  
Versión más estricta que evalúa la precisión del bounding box en múltiples umbrales desde 50% hasta 95%.

| Clase | mAP@50-95 | Interpretación |
|-------|-----------|----------------|
| Calculadora | 0.878 | El bounding box de la calculadora es muy preciso |
| Muñeco Tejido | 0.470 | El bounding box del muñeco es menos exacto |
| **General** | **0.674** | En promedio los bounding boxes son aceptables |

Aquí se nota la mayor diferencia entre las dos clases. La calculadora (0.878) supera ampliamente al muñeco tejido (0.470). Esto en las pruebas se verá como que el rectángulo de detección queda muy ajustado sobre la calculadora, pero sobre el muñeco puede quedar un poco más holgado o desplazado. Esto es normal dado que el muñeco tiene contornos irregulares y su forma varía mucho dependiendo del ángulo de la foto.

---

## Dataset
- **Plataforma:** Roboflow
- **Total imágenes:** 194
- **Clases:** calculadora, muneco_tejido
- **División:** 65% train / 20% valid / 15% test
- **Formato:** YOLOv8

---

## Arquitectura
Se utilizó **YOLOv8n** (You Only Look Once v8 nano) de Ultralytics. Es una red neuronal convolucional de una sola etapa que divide la imagen en una cuadrícula y predice simultáneamente bounding boxes y clases en una sola pasada, lo que la hace muy rápida para inferencia en tiempo real.