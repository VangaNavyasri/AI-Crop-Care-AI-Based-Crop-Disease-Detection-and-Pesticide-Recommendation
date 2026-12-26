import os
import json
import numpy as np
import tensorflow as tf

from PIL import Image

MODEL_PATH = "model/crop_disease_model.keras"
CLASS_PATH = "model/class_names.json"

IMG_SIZE = (224, 224)


def load_model_and_classes():

    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError(
            "Trained model not found. Run train_model.py first."
        )

    if not os.path.exists(CLASS_PATH):
        raise FileNotFoundError(
            "Class names not found. Run train_model.py first."
        )

    model = tf.keras.models.load_model(MODEL_PATH)

    with open(CLASS_PATH, "r") as file:
        class_names = json.load(file)

    return model, class_names


def preprocess_image(image):

    image = image.convert("RGB")
    image = image.resize(IMG_SIZE)

    image_array = np.array(image, dtype=np.float32)

    image_array = np.expand_dims(image_array, axis=0)

    return image_array


def predict_disease(image, model, class_names):

    processed_image = preprocess_image(image)

    predictions = model.predict(
        processed_image,
        verbose=0
    )

    predicted_index = int(np.argmax(predictions[0]))

    confidence = float(
        predictions[0][predicted_index]
    ) * 100

    disease = class_names[predicted_index]

    # Display top 3 predictions for debugging
    top_indices = np.argsort(predictions[0])[-3:][::-1]

    print("\nTop 3 Predictions:")

    for index in top_indices:
        print(
            f"{class_names[index]}: "
            f"{predictions[0][index] * 100:.2f}%"
        )

    return disease, confidence