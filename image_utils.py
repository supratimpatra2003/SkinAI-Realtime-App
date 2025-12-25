
import numpy as np
from PIL import Image

def preprocess_image(image):
    image = image.resize((224,224))
    img = np.array(image) / 255.0
    return img.reshape(1,224,224,3)
