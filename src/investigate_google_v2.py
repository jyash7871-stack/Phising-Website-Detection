import pandas as pd
import numpy as np
import joblib

from sklearn.preprocessing import StandardScaler


# Load training data and model
X_train = pd.read_csv("data/X_train_v2.csv")
y_train = pd.read_csv("data/y_train_v2.csv").values.ravel()

model = joblib.load("models/random_forest_model_v2.pkl")


# Extract Google's features
google = {
    "URLLength": 18,
    "DomainLength": 10,
    "IsDomainIP": 0,
    "TLDLength": 3,
    "NoOfSubDomain": 0,
    "HasObfuscation": 0,
    "NoOfObfuscatedChar": 0,
    "ObfuscationRatio": 0.0,
    "NoOfLettersInURL": 14,
    "LetterRatioInURL": 14 / 18,
    "NoOfDegitsInURL": 0,
    "DegitRatioInURL": 0.0,
    "NoOfEqualsInURL": 0,
    "NoOfQMarkInURL": 0,
    "NoOfAmpersandInURL": 0,
    "NoOfOtherSpecialCharsInURL": 4,
    "SpacialCharRatioInURL": 4 / 18,
    "IsHTTPS": 1
}

google_df = pd.DataFrame([google])
google_df = google_df[X_train.columns]


# 1. Check HTTPS and labels
print("\nLABEL DISTRIBUTION BY HTTPS")
print(pd.crosstab(
    X_train["IsHTTPS"],
    y_train,
    normalize="index"
))


# 2. Search for exact matching feature rows
matches = X_train.eq(google_df.iloc[0]).all(axis=1)

print("\nEXACT MATCHES:", matches.sum())

if matches.sum() > 0:
    print("Matching labels:")
    print(pd.Series(y_train[matches.values]).value_counts())


# 3. Find the 10 closest training examples
scaler = StandardScaler()

X_scaled = scaler.fit_transform(X_train)
google_scaled = scaler.transform(google_df)

distances = np.linalg.norm(
    X_scaled - google_scaled,
    axis=1
)

nearest = np.argsort(distances)[:10]

print("\n10 CLOSEST TRAINING EXAMPLES")

for i in nearest:
    print(
        "Distance:", round(distances[i], 3),
        "| Label:", y_train[i]
    )