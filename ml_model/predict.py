import os
import math
import pickle

MODEL_PATH = "ml_model/model.pkl"


def calculate_entropy(file_path):
    try:
        with open(file_path, "rb") as f:
            data = f.read()

        if len(data) == 0:
            return 0

        entropy = 0
        for x in range(256):
            p_x = data.count(bytes([x])) / len(data)
            if p_x > 0:
                entropy += -p_x * math.log2(p_x)

        return entropy
    except:
        return 0


def extract_features(file_path):
    size = os.path.getsize(file_path)
    entropy = calculate_entropy(file_path)
    return [size, entropy]


def load_model():
    with open(MODEL_PATH, "rb") as f:
        return pickle.load(f)


model = None
try:
    model = load_model()
except:
    print("Model not found. Train first!")


def predict_file(file_path):
    if model is None:
        return 0

    features = extract_features(file_path)
    return model.predict([features])[0]