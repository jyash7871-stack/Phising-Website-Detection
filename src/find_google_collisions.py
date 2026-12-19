import pandas as pd

from feature_extraction_v2 import extract_features_v2


# Load the V2 dataset containing URLs and labels
df = pd.read_csv("data/cleaned_urls.csv")

# Extract Google's features
google_features = extract_features_v2("https://google.com")

# Calculate features for every URL
matches = []

for _, row in df.iterrows():

    features = extract_features_v2(row["URL"])

    if features == google_features:

        matches.append({
            "URL": row["URL"],
            "Label": row["label"]
        })


# Display matching URLs
print("\nGOOGLE FEATURE COLLISIONS")

print("Total matches:", len(matches))

for item in matches:
    label = "Phishing" if item["Label"] == 0 else "Legitimate"

    print("\nURL:", item["URL"])
    print("Label:", label)