import pandas as pd

from feature_extraction_v2 import extract_features_v2


# Load the original dataset
df = pd.read_csv("data/PhiUSIIL_Phishing_URL_Dataset.csv")

# Select 5 random URLs
sample = df.sample(n=5, random_state=42)

# Original feature columns
feature_columns = [
    "URLLength",
    "DomainLength",
    "IsDomainIP",
    "TLDLength",
    "NoOfSubDomain",
    "HasObfuscation",
    "NoOfObfuscatedChar",
    "ObfuscationRatio",
    "NoOfLettersInURL",
    "LetterRatioInURL",
    "NoOfDegitsInURL",
    "DegitRatioInURL",
    "NoOfEqualsInURL",
    "NoOfQMarkInURL",
    "NoOfAmpersandInURL",
    "NoOfOtherSpecialCharsInURL",
    "SpacialCharRatioInURL",
    "IsHTTPS"
]

# Compare calculated features with original features
for _, row in sample.iterrows():

    url = row["URL"]

    calculated = extract_features_v2(url)

    print("\nURL:", url)
    print("\nFeature comparisons:")

    for feature in feature_columns:

        original_value = row[feature]
        calculated_value = calculated[feature]

        print(
            feature,
            "| Original:", original_value,
            "| Our calculation:", calculated_value
        )