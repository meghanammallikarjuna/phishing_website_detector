from flask import Flask, render_template, request
import joblib
from features import extract_features

app = Flask(__name__)

model = joblib.load("phishing_model.pkl")
scaler = joblib.load("scaler.pkl")

THRESHOLD = 50  # strict

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/check", methods=["POST"])
def check():
    url = request.form["url"]
    features, state = extract_features(url)

    if state == "invalid":
        return render_template("result.html", url=url, result="Invalid URL", probability=None, score=THRESHOLD)

    scaled = scaler.transform([features])
    prob = model.predict_proba(scaled)[0][1] * 100

    if prob > THRESHOLD:
        result = "Phishing"
    else:
        result = "Legitimate"

    return render_template("result.html", url=url, result=result, probability=round(prob, 2), score=THRESHOLD)

if __name__ == "__main__":
    app.run(debug=True)
