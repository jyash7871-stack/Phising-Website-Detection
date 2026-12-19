import pandas as pd

from feature_extraction import extract_features


# 1. Load the cleaned dataset
df = pd.read_csv("data/cleaned_urls.csv")

print("Loaded dataset:", df.shape)


# 2. Extract features from every URL
features_list = []

for url in df["URL"]:

    features = extract_features(url)

    features_list.append(features)


# 3. Convert extracted features into a DataFrame
features_df = pd.DataFrame(features_list)


# 4. Add the original labels
features_df["label"] = df["label"].values


# 5. Save the feature dataset
features_df.to_csv("data/features.csv", index=False)

print("Feature extraction completed!")
print("Final dataset shape:", features_df.shape)
print("Saved to: data/features.csv")