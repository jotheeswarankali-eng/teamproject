from flask import Flask, render_template, request, jsonify
from transformers import pipeline
import os

app = Flask(__name__)

# Load AI model (pretrained sentiment model for demo)
classifier = pipeline(
    "sentiment-analysis",
    model="distilbert-base-uncased-finetuned-sst-2-english"
)

# Home Page
@app.route("/")
def home():
    return render_template("index.html")


# Prediction API
@app.route("/predict", methods=["POST"])
def predict():

    data = request.get_json()

    if not data or "text" not in data:
        return jsonify({"error": "No text provided"}), 400

    news_text = data["text"]

    try:
        result = classifier(news_text)[0]

        label = result["label"]
        score = result["score"]

        # Convert sentiment into fake/real (demo logic)
        if label == "POSITIVE":
            final_label = "REAL NEWS ✅"
        else:
            final_label = "FAKE NEWS 🚨"

        return jsonify({
            "label": final_label,
            "score": float(score)
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# Run server (Render compatible)
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)