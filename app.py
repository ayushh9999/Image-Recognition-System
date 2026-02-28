"""
Flask web application for Image Recognition System.

Provides:
  - GET  /          → Upload page
  - POST /predict   → Accepts an image, returns JSON predictions
  - GET  /health    → Health-check endpoint
"""

import os
import uuid
import time

from flask import Flask, request, jsonify, render_template, url_for
from werkzeug.utils import secure_filename

from config import (
    UPLOAD_FOLDER,
    ALLOWED_EXTENSIONS,
    MAX_CONTENT_LENGTH,
    SECRET_KEY,
    DEBUG,
)
from models.classifier import classifier
from utils import load_and_preprocess, allowed_file


# ── App factory ──────────────────────────────────────────────
def create_app() -> Flask:
    app = Flask(__name__)
    app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
    app.config["MAX_CONTENT_LENGTH"] = MAX_CONTENT_LENGTH
    app.config["SECRET_KEY"] = SECRET_KEY

    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

    # ── Routes ───────────────────────────────────────────────

    @app.route("/")
    def index():
        """Serve the upload / prediction UI."""
        return render_template("index.html")

    @app.route("/predict", methods=["POST"])
    def predict():
        """
        Accept an uploaded image, classify it, and return results.

        Returns JSON:
        {
          "success": true,
          "predictions": [...],
          "image_url": "/static/uploads/xxx.jpg",
          "inference_time_ms": 123.4
        }
        """
        if "file" not in request.files:
            return jsonify({"success": False, "error": "No file uploaded."}), 400

        file = request.files["file"]

        if file.filename == "":
            return jsonify({"success": False, "error": "No file selected."}), 400

        if not allowed_file(file.filename, ALLOWED_EXTENSIONS):
            return (
                jsonify(
                    {
                        "success": False,
                        "error": f"Invalid file type. Allowed: {', '.join(sorted(ALLOWED_EXTENSIONS))}",
                    }
                ),
                400,
            )

        # Save with a unique name to avoid collisions
        ext = file.filename.rsplit(".", 1)[1].lower()
        unique_name = f"{uuid.uuid4().hex}.{ext}"
        save_path = os.path.join(app.config["UPLOAD_FOLDER"], unique_name)
        file.save(save_path)

        try:
            # Preprocess & predict
            start = time.perf_counter()
            preprocessed = load_and_preprocess(save_path)
            result = classifier.predict(preprocessed)
            elapsed_ms = round((time.perf_counter() - start) * 1000, 1)

            image_url = url_for(
                "static", filename=f"uploads/{unique_name}", _external=False
            )

            return jsonify(
                {
                    "success": True,
                    "label": result["label"],
                    "confidence": result["confidence"],
                    "summary": result["summary"],
                    "image_url": image_url,
                    "inference_time_ms": elapsed_ms,
                }
            )
        except Exception as exc:
            return jsonify({"success": False, "error": str(exc)}), 500

    @app.route("/health")
    def health():
        return jsonify({"status": "ok"})

    return app


# ── Entrypoint ───────────────────────────────────────────────
if __name__ == "__main__":
    from config import HOST, PORT

    app = create_app()
    print(f"[INFO] Starting server on http://{HOST}:{PORT}")
    app.run(host=HOST, port=PORT, debug=DEBUG)
