
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


# ==========================================
# 1. LOAD DATASET
# ==========================================

data = pd.read_csv("dataset_irrigation_large.csv")

X = data.drop("Label", axis=1)
y = data["Label"]


# ==========================================
# 2. SPLIT DATASET
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


# ==========================================
# 3. CREATE MODEL
# ==========================================

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)


# ==========================================
# 4. TRAIN MODEL
# ==========================================

model.fit(X_train, y_train)


# ==========================================
# 5. EVALUATE MODEL
# ==========================================

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("\n========== MODEL TRAINING ==========")
print("Training completed successfully.")

print("\n========== MODEL EVALUATION ==========")
print("Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:")
print(classification_report(y_test, predictions, zero_division=0))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions))


# ==========================================
# 6. SAVE TRAINED MODEL
# ==========================================

joblib.dump(model, "irrigation_fault_model.pkl")

print("\nTrained model saved successfully.")
print("File: irrigation_fault_model.pkl")
