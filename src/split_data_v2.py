import pandas as pd

from sklearn.model_selection import train_test_split


# 1. Load V2 feature dataset
df = pd.read_csv("data/features_v2.csv")

print("Dataset loaded:", df.shape)


# 2. Separate features and labels
X = df.drop("label", axis=1)
y = df["label"]


# 3. Split into training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


# 4. Save all four files
X_train.to_csv("data/X_train_v2.csv", index=False)
X_test.to_csv("data/X_test_v2.csv", index=False)

y_train.to_csv("data/y_train_v2.csv", index=False)
y_test.to_csv("data/y_test_v2.csv", index=False)


# 5. Display results
print("\nV2 data splitting completed!")

print("Training features:", X_train.shape)
print("Testing features:", X_test.shape)

print("Training labels:", y_train.shape)
print("Testing labels:", y_test.shape)