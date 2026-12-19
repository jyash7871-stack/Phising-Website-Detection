
import pandas as pd

# 1. Load the original dataset
file_path = "data/PhiUSIIL_Phishing_URL_Dataset.csv"

df = pd.read_csv(file_path)

print("Original dataset shape:", df.shape)

# 2. Keep only URL and label
df = df[["URL", "label"]].copy()

# 3. Remove records with missing URLs or labels
df = df.dropna(subset=["URL", "label"])

# 4. Remove extra spaces from URLs
df["URL"] = df["URL"].astype(str).str.strip()

# 5. Remove empty URLs
df = df[df["URL"] != ""]

# 6. Check duplicate URLs with conflicting labels
label_counts = df.groupby("URL")["label"].nunique()

conflicting_urls = label_counts[label_counts > 1].index

print("URLs with conflicting labels:", len(conflicting_urls))

# 7. Remove conflicting URLs
df = df[~df["URL"].isin(conflicting_urls)]

# 8. Remove exact duplicate URL records
df = df.drop_duplicates(subset=["URL"])

# 9. Verify the label values
print("\nLabel distribution:")
print(df["label"].value_counts())

# 10. Display final dataset information
print("\nFinal dataset shape:", df.shape)

# 11. Save the cleaned dataset
output_path = "data/cleaned_urls.csv"

df.to_csv(output_path, index=False)

print("\nCleaned dataset saved successfully!")
print("File:", output_path)
