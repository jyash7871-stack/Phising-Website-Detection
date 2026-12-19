import pandas as pd

from feature_extraction import extract_features

# Load original dataset
df = pd.read_csv("data/PhiUSIIL_Phishing_URL_Dataset.csv")

# Extract our current 8 features
features_df = pd.DataFrame(
    df["URL"].astype(str).apply(extract_features).tolist()
)

# Find records with the same features as Google
google_features = extract_features("https://google.com")

matches = features_df.eq(
    pd.Series(google_features)
).all(axis=1)

# Select useful original URL-based features
columns = [
    "URL",
    "label",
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

print("\nGOOGLE-LIKE URLS:")
print(df.loc[matches, columns].head(10).to_string(index=False))

print("\nLEGITIMATE URL EXAMPLES:")
print(
    df[df["label"] == 1][columns].head(10).to_string(index=False)
)