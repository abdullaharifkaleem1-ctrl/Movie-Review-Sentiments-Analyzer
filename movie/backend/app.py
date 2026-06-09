"""
===========================================
  MOVIE SENTIMENT ANALYZER - BACKEND
===========================================
  NLP Assignment 3 & 4 — Muhammad Abdullah Arif & Maqsood Ahmed
  UMT Lahore
===========================================
"""

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from transformers import pipeline
import os, time

# ── Build absolute path to frontend folder ────────────────────────────────────
BASE_DIR     = os.path.dirname(os.path.abspath(__file__))   # .../backend
FRONTEND_DIR = os.path.join(BASE_DIR, "..", "frontend")     # .../frontend

app = Flask(__name__, static_folder=FRONTEND_DIR, static_url_path="")
CORS(app)

# ── Load the AI model ─────────────────────────────────────────────────────────
print("\n⏳  Loading DistilBERT model...\n")
classifier = pipeline(
    "text-classification",
    model="distilbert-base-uncased-finetuned-sst-2-english"
)
print("✅  Model loaded! Server is ready.\n")

# ── Serve the frontend ────────────────────────────────────────────────────────
@app.route("/")
def serve_frontend():
    return send_from_directory(FRONTEND_DIR, "index.html")

# ── Analyze endpoint ──────────────────────────────────────────────────────────
@app.route("/analyze", methods=["POST"])
def analyze():
    data   = request.get_json()
    review = data.get("review", "").strip()

    if not review:
        return jsonify({"error": "Please type a review first!"}), 400
    if len(review) < 3:
        return jsonify({"error": "Review is too short. Please write more!"}), 400
    if len(review) > 1000:
        return jsonify({"error": "Review is too long. Please keep it under 1000 characters."}), 400

    start_time = time.time()
    result     = classifier(review)[0]
    elapsed    = round((time.time() - start_time) * 1000)

    label      = result["label"]
    confidence = round(result["score"] * 100, 1)

    if confidence >= 90:
        confidence_level = "Very sure"
    elif confidence >= 75:
        confidence_level = "Fairly sure"
    elif confidence >= 60:
        confidence_level = "A bit unsure"
    else:
        confidence_level = "Not very sure"

    if label == "POSITIVE":
        emoji, color, message = "😊", "green", "This review sounds Positive!"
    else:
        emoji, color, message = "😞", "red",   "This review sounds Negative!"

    return jsonify({
        "label":            label,
        "confidence":       confidence,
        "confidence_level": confidence_level,
        "emoji":            emoji,
        "color":            color,
        "message":          message,
        "time_ms":          elapsed,
        "review_length":    len(review)
    })

# ── Health check ──────────────────────────────────────────────────────────────
@app.route("/health")
def health():
    return jsonify({"status": "ok", "model": "distilbert-base-uncased-finetuned-sst-2-english"})

# ── Start server (Railway uses $PORT) ─────────────────────────────────────────
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    print(f"🚀  Starting server on port {port}")
    app.run(debug=False, host="0.0.0.0", port=port)
