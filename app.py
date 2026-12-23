from flask import Flask, render_template, request, redirect
import json
import math
import os

from feature_extraction import extract_features

app = Flask(__name__)

HISTORY_FILE = "scan_history.json"

# Load trained model
with open("phishing_model.json", "r") as file:
    model = json.load(file)


# Load scan history
def load_history():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r") as file:
            return json.load(file)
    return []


# Save scan history
def save_history(history):
    with open(HISTORY_FILE, "w") as file:
        json.dump(history, file, indent=4)


# Predict website
def predict_url(url):

    features = extract_features(url)

    scores = {}

    total_count = sum(model[label]["count"] for label in ["0", "1"])

    for label in ["0", "1"]:

        details = model[label]

        mean = details["mean"]
        variance = details["variance"]
        count = details["count"]

        score = math.log(count / total_count)

        for i in range(len(features)):

            var = max(variance[i], 1e-9)

            score += (
                -0.5 * math.log(2 * math.pi * var)
                - ((features[i] - mean[i]) ** 2) / (2 * var)
            )

        scores[label] = score

    prediction = max(scores, key=scores.get)

    highest = max(scores.values())

    probability_0 = math.exp(scores["0"] - highest)
    probability_1 = math.exp(scores["1"] - highest)

    risk_score = (
        probability_1 / (probability_0 + probability_1)
    ) * 100

    if prediction == "1":
        result = "Phishing Website"
    else:
        result = "Legitimate Website"

    return result, round(risk_score, 2)


# Home page
@app.route("/", methods=["GET", "POST"])
def home():

    result = None
    url = ""
    risk_score = None

    scan_history = load_history()

    if request.method == "POST":

        url = request.form.get("url", "").strip()

        if url:

            try:
                result, risk_score = predict_url(url)

                new_scan = {
                    "url": url,
                    "result": result,
                    "risk_score": risk_score
                }

                scan_history.insert(0, new_scan)

                scan_history = scan_history[:10]

                save_history(scan_history)

            except Exception as e:
                result = "Error: " + str(e)

    return render_template(
        "index.html",
        result=result,
        url=url,
        risk_score=risk_score,
        scan_history=scan_history
    )


# Clear scan history
@app.route("/clear-history")
def clear_history():

    save_history([])

    return redirect("/")


# Run website
if __name__ == "__main__":
    app.run(debug=True)