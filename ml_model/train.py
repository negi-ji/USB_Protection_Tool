import os
import pickle
from sklearn.ensemble import RandomForestClassifier
from predict import extract_features

DATASET_PATH = "dataset/"
MODEL_PATH = "ml_model/model.pkl"

X = []
y = []

print("Loading dataset...")

for label in ["malware", "safe"]:
    folder = os.path.join(DATASET_PATH, label)

    print("Checking:", folder)

    if not os.path.exists(folder):
        print("Missing:", folder)
        continue

    for file in os.listdir(folder):
        path = os.path.join(folder, file)

        try:
            features = extract_features(path)
            X.append(features)

            if label == "malware":
                y.append(1)
            else:
                y.append(0)

            print("Processed:", path)

        except Exception as e:
            print("Error:", e)

print("Samples:", len(X))

if len(X) == 0:
    print("❌ No data found!")
    exit()

model = RandomForestClassifier()
model.fit(X, y)

with open(MODEL_PATH, "wb") as f:
    pickle.dump(model, f)

print("✅ Model trained with entropy + size!")