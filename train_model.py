import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib
from features import extract_features

df = pd.read_csv("dataset.csv")

X = []
y = []

for index, row in df.iterrows():
    url = row["url"]
    label = row["label"]
    features, state = extract_features(url)
    if features is not None:
        X.append(features)
        y.append(label)

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

model = RandomForestClassifier(n_estimators=600, random_state=42)
model.fit(X_scaled, y)

joblib.dump(model, "phishing_model.pkl")
joblib.dump(scaler, "scaler.pkl")

print("Training completed successfully.")
