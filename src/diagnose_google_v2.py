import pandas as pd
import joblib

from feature_extraction_v2 import extract_features_v2


# Load the V2 model
model = joblib.load("models/random_forest_model_v2.pkl")


# Extract features from Google
url = "https://google.com"

features = extract_features_v2(url)

input_data = pd.DataFrame([features])

input_data = input_data.reindex(
    columns=model.feature_names_in_
)


# Display extracted features
print("\nGOOGLE FEATURES")

for name, value in features.items():
    print(name, ":", value)


# Get model prediction
prediction = model.predict(input_data)[0]
probabilities = model.predict_proba(input_data)[0]

print("\nMODEL PREDICTION:", prediction)

print("\nCLASS PROBABILITIES:")

for label, probability in zip(model.classes_, probabilities):
    print(label, ":", round(probability * 100, 2), "%")


# Display the most important features
importance = pd.DataFrame({
    "Feature": model.feature_names_in_,
    "Importance": model.feature_importances_
})

importance = importance.sort_values(
    by="Importance",
    ascending=False
)

print("\nTOP 10 IMPORTANT FEATURES")
print(importance.head(10).to_string(index=False))