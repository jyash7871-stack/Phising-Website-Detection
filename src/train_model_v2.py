import pandas as pd
import joblib

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)


# 1. Load V2 training and testing data
X_train = pd.read_csv("data/X_train_v2.csv")
X_test = pd.read_csv("data/X_test_v2.csv")

y_train = pd.read_csv("data/y_train_v2.csv").values.ravel()
y_test = pd.read_csv("data/y_test_v2.csv").values.ravel()

print("Training data:", X_train.shape)
print("Testing data:", X_test.shape)


# 2. Create the Random Forest model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42,
    n_jobs=-1
)


# 3. Train the model
print("\nTraining V2 model...")

model.fit(X_train, y_train)


# 4. Make predictions
y_pred = model.predict(X_test)


# 5. Evaluate the model
accuracy = accuracy_score(y_test, y_pred)

print("\nV2 Model Accuracy:", accuracy)

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))


# 6. Save the V2 model
joblib.dump(model, "models/random_forest_model_v2.pkl")

print("\nV2 model saved successfully!")