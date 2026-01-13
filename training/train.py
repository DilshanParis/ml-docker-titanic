# Model training script

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib
from pathlib import Path

# Paths
DATA_PATH = Path("data/train.csv")
MODEL_PATH = Path("models/model.joblib")

# Load data
df = pd.read_csv(DATA_PATH)

# Select features and target
X = df[
    ["Pclass", "Sex", "Age", "Fare", "Embarked"]
]
y = df["Survived"]

# Handle missing values
X["Age"] = X["Age"].fillna(X["Age"].median())
X["Embarked"] = X["Embarked"].fillna("Unknown")

# Define feature types
numeric_features = ["Pclass", "Age", "Fare"]
categorical_features = ["Sex", "Embarked"]

# Preprocessing
preprocessor = ColumnTransformer(
    transformers=[
        ("num", "passthrough", numeric_features),
        ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_features),
    ]
)

# Model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# Pipeline
pipeline = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        ("classifier", model),
    ]
)

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train
pipeline.fit(X_train, y_train)

# Evaluate
preds = pipeline.predict(X_test)
accuracy = accuracy_score(y_test, preds)
print(f"Validation Accuracy: {accuracy:.4f}")

# Save model
MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
joblib.dump(pipeline, MODEL_PATH)

print(f"Model saved to {MODEL_PATH}")
