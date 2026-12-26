
import os
import json
import tensorflow as tf

from tensorflow.keras import layers, models
from tensorflow.keras.callbacks import (
    EarlyStopping,
    ModelCheckpoint,
    ReduceLROnPlateau
)

# =====================================
# 1. PROJECT SETTINGS
# =====================================

DATASET_DIR = r"C:\Users\navya\Downloads\AI_Crop_Disease_Detection_Website\plantvillage_download\extracted\raw\color"

MODEL_DIR = "model"

IMG_SIZE = (128, 128)
BATCH_SIZE = 16
EPOCHS = 10

os.makedirs(MODEL_DIR, exist_ok=True)

# =====================================
# 2. CHECK DATASET
# =====================================

if not os.path.exists(DATASET_DIR):
    raise FileNotFoundError("Dataset folder not found!")

print("Loading dataset...")

# =====================================
# 3. LOAD TRAINING DATA
# =====================================

train_data = tf.keras.utils.image_dataset_from_directory(
    DATASET_DIR,
    validation_split=0.2,
    subset="training",
    seed=123,
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    shuffle=True
)

# =====================================
# 4. LOAD VALIDATION DATA
# =====================================

validation_data = tf.keras.utils.image_dataset_from_directory(
    DATASET_DIR,
    validation_split=0.2,
    subset="validation",
    seed=123,
    image_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    shuffle=False
)

# =====================================
# 5. SAVE CLASS NAMES
# =====================================

class_names = train_data.class_names

print("\nDetected classes:")
print(class_names)

with open(
    os.path.join(MODEL_DIR, "class_names.json"),
    "w"
) as file:
    json.dump(class_names, file, indent=4)

# =====================================
# 6. OPTIMIZE DATASET
# =====================================

AUTOTUNE = tf.data.AUTOTUNE

train_data = train_data.prefetch(
    buffer_size=AUTOTUNE
)

validation_data = validation_data.prefetch(
    buffer_size=AUTOTUNE
)

# =====================================
# 7. BUILD CNN MODEL
# =====================================

# Lightweight CNN model

model = models.Sequential([

    layers.Input(shape=(128, 128, 3)),

    layers.Rescaling(1./255),

    layers.RandomFlip("horizontal"),

    layers.Conv2D(
        8, (3, 3),
        activation="relu",
        padding="same"
    ),

    layers.MaxPooling2D(),

    layers.Conv2D(
        16, (3, 3),
        activation="relu",
        padding="same"
    ),

    layers.MaxPooling2D(),

    layers.Conv2D(
        32, (3, 3),
        activation="relu",
        padding="same"
    ),

    layers.GlobalAveragePooling2D(),

    layers.Dense(32, activation="relu"),

    layers.Dropout(0.3),

    layers.Dense(
        len(class_names),
        activation="softmax"
    )
])

model.compile(
    optimizer="adam",
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"]
)

model.summary()


# =====================================
# 8. COMPILE MODEL
# =====================================

model.compile(
    optimizer="adam",
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"]
)

model.summary()

# =====================================
# 9. CALLBACKS
# =====================================

best_model_path = os.path.join(
    MODEL_DIR,
    "crop_disease_model.keras"
)

callbacks = [

    ModelCheckpoint(
        best_model_path,
        monitor="val_accuracy",
        save_best_only=True,
        mode="max",
        verbose=1
    ),

    EarlyStopping(
        monitor="val_loss",
        patience=3,
        restore_best_weights=True,
        verbose=1
    ),

    ReduceLROnPlateau(
        monitor="val_loss",
        factor=0.5,
        patience=2,
        verbose=1
    )
]

# =====================================
# 10. TRAIN MODEL
# =====================================

print("\nStarting model training...\n")

history = model.fit(
    train_data,
    validation_data=validation_data,
    epochs=EPOCHS,
    callbacks=callbacks
)

# =====================================
# 11. SAVE FINAL MODEL
# =====================================

model.save(best_model_path)

print("\n================================")
print("MODEL TRAINING COMPLETED!")
print("================================")

print("Model saved at:", best_model_path)

print(
    "Class names saved at:",
    os.path.join(MODEL_DIR, "class_names.json")
)

print("\nDetected classes:", class_names)
