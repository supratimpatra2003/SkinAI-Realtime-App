
import numpy as np
from tensorflow.keras.models import load_model
from utils.image_utils import preprocess_image

model = None

def load():
    global model
    if model is None:
        model = load_model("model/skin_model.h5")

def predict_image(image):
    load()
    img = preprocess_image(image)
    preds = model.predict(img)[0]
    return {
        "Acne": float(preds[0]),
        "Eczema": float(preds[1]),
        "Normal": float(preds[2])
    }
