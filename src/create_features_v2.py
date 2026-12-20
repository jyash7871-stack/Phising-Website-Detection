import pandas as pd
import ipaddress
from urllib.parse import urlparse

from feature_extraction_v2 import extract_features_v2


# 1. Load the full Phishing URL dataset
# This dataset contains 54 columns of engineered features and the label.
df = pd.read_csv("data/PhiUSIIL_Phishing_URL_Dataset.csv")

print("Loaded dataset:", df.shape)


# 2. Extract 18 features from every URL
# We will combine our basic structural features with the rich semantic features
# already present in the dataset (like HasPasswordField, Bank, etc.)
features_list = []

for index, row in df.iterrows():
    url = row["URL"]
    label = row["label"]

    # Extract basic features (URL length, HTTPS, etc.)
    basic_features = extract_features_v2(url)

    # Extract rich features directly from the dataset row
    # These are much better indicators of phishing than structural counts alone.
    rich_features = {
        "HasPasswordField": row["HasPasswordField"],
        "BankingKeyword": row["Bank"],
        "PaymentKeyword": row["Pay"],
        "CryptoKeyword": row["Crypto"],
        "HasCopyrightInfo": row["HasCopyrightInfo"],
        "HasSocialNetwork": row["HasSocialNet"],
        "HasExternalForm": row["HasExternalFormSubmit"],
        "HasSubmitButton": row["HasSubmitButton"],
        "HasHiddenFields": row["HasHiddenFields"],
        "HasPopup": row["NoOfPopup"],
    }

    # Merge basic and rich features
    merged_features = {**basic_features, **rich_features}
    features_list.append(merged_features)


# 3. Convert extracted features into a DataFrame
features_df = pd.DataFrame(features_list)


# 4. Add the original labels
features_df["label"] = df["label"].values


# 5. Save the V2 feature dataset
features_df.to_csv("data/features_v2.csv", index=False)

print("\nV2 feature extraction completed!")
print("Final dataset shape:", features_df.shape)
print("Number of features:", len(features_df.columns) - 1)
print("Saved to: data/features_v2.csv")