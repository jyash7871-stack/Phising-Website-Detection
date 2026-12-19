import pandas as pd
import joblib

# Load training data and trained model
X_train = pd.read_csv("data/X_train.csv")
y_train = pd.read_csv("data/y_train.csv").values.ravel()

model = joblib.load("models/random_forest_model.pkl")

# Features extracted from https://google.com
google_features = {
    "url_length": 18,
    "uses_https": 1,
    "has_ip_address": 0,
    "number_of_dots": 1,
    "has_hyphen": 0,
    "has_at_symbol": 0,
    "keyword_count": 0,
    "parameter_count": 0
}

# Find training records with exactly the same features
matches = X_train.eq(pd.Series(google_features)).all(axis=1)

print("EXACT MATCHES IN TRAINING DATA")
print("Total matches:", matches.sum())

if matches.sum() > 0:
    print("\nLabels of matching records:")
    print(pd.Series(y_train[matches.values]).value_counts())

# Display feature importance
importance = pd.DataFrame({
    "Feature": X_train.columns,
    "Importance": model.feature_importances_
})

importance = importance.sort_values(
    by="Importance",
    ascending=False
)

print("\nFEATURE IMPORTANCE")
print(importance.to_string(index=False))