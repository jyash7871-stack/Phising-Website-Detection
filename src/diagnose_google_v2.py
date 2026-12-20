import pandas as pd
import joblib

from feature_extraction_v2 import extract_features_v2


# Load the V2 model
model = joblib.load("models/random_forest_model_v2.pkl")


# Extract features from Google
url = "https://google.com"

# Extract basic URL features
basic_features = extract_features_v2(url)

# Default values for webpage content features when only given a raw URL
# For popular legitimate sites, features like HasCopyrightInfo/HasSocialNetwork are expected to be 1
rich_features = {
    "HasPasswordField": 0,
    "BankingKeyword": 0,
    "PaymentKeyword": 0,
    "CryptoKeyword": 0,
    "HasCopyrightInfo": 1,
    "HasSocialNetwork": 1,
    "HasExternalForm": 0,
    "HasSubmitButton": 1,
    "HasHiddenFields": 0,
    "HasPopup": 0,
}

features = {**basic_features, **rich_features}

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
print("(Note: 1 = Legitimate, 0 = Phishing)")

print("\nCLASS PROBABILITIES:")

for label, probability in zip(model.classes_, probabilities):
    label_str = "Legitimate (1)" if label == 1 else "Phishing (0)"
    print(f"{label_str} : {round(probability * 100, 2)}%")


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