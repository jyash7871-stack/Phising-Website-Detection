import pandas as pd

from feature_extraction import extract_features

# Load original dataset
df = pd.read_csv("data/PhiUSIIL_Phishing_URL_Dataset.csv")

# Extract Google's features
google_features = extract_features("https://google.com")

# Extract features from original dataset URLs
features_df = pd.DataFrame(
    df["URL"].astype(str).apply(extract_features).tolist()
)

# Find URLs with exactly the same features as Google
matches = features_df.eq(
    pd.Series(google_features)
).all(axis=1)

# Display matching URLs
matching_data = df.loc[matches, ["URL", "label"]]

print("Google feature combination matches:",
      len(matching_data))

print("\nLabel distribution:")
print(matching_data["label"].value_counts())

print("\nFirst 15 matching URLs:")
print(matching_data.head(15).to_string(index=False))