import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib

# Load dataset
df = pd.read_csv("dataset.csv", header=None)

print("Original Shape:", df.shape)

# Remove rows with missing values
df = df.dropna()

print("Shape After Cleaning:", df.shape)

# Features
X = df.iloc[:, :-1]

# Labels
y = df.iloc[:, -1]

print("\nClasses:")
print(y.value_counts())

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Train model
model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)

print("\nTraining Model...")
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, y_pred)

print(f"\nAccuracy: {accuracy*100:.2f}%")

# Save model
joblib.dump(model, "sign_language_model.pkl")

print("\nModel Saved Successfully!")