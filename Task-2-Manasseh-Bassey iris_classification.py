# iris_classification.py
# Basic classification model using the Iris dataset

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# 1. Load the dataset
file_path = r"C:\Users\DELL\Desktop\DecodeLAB\iris.csv"
df = pd.read_csv(file_path)

# Inspect the dataset
print("First 5 rows of the dataset:")
print(df.head())
print("\nDataset info:")
print(df.info())

# 2. Split into features (X) and target (y)
# Assuming the last column is the target (species)
X = df.iloc[:, :-1]   # all columns except last
y = df.iloc[:, -1]    # last column

# 3. Split into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 4. Train a simple classification model (Logistic Regression)
model = LogisticRegression(max_iter=200)
model.fit(X_train, y_train)

# 5. Make predictions
y_pred = model.predict(X_test)

# 6. Evaluate the model
accuracy = accuracy_score(y_test, y_pred)
print("\nModel Accuracy:", accuracy)
