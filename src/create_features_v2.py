import pandas as pd

from feature_extraction_v2 import extract_features_v2


# 1. Load the cleaned URL dataset
df = pd.read_csv("data/cleaned_urls.csv")

print("Loaded dataset:", df.shape)


# 2. Extract 18 features from every URL
features_list = []

for url in df["URL"]:

    features = extract_features_v2(url)

    features_list.append(features)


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