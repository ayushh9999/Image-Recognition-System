"""
Configuration settings for the Image Recognition System.
"""

import os

# Base directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Upload settings
UPLOAD_FOLDER = os.path.join(BASE_DIR, "static", "uploads")
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "gif", "bmp", "webp"}
MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16 MB max upload size

# Model settings
MODEL_INPUT_SIZE = (384, 384)  # EfficientNetV2S input size
MODEL_NAME = "EfficientNetV2S"

# Flask settings
SECRET_KEY = os.environ.get("SECRET_KEY", "image-recognition-secret-key-2026")
DEBUG = os.environ.get("FLASK_DEBUG", "True").lower() in ("true", "1", "yes")
HOST = os.environ.get("FLASK_HOST", "0.0.0.0")
PORT = int(os.environ.get("FLASK_PORT", 5000))

# Prediction settings
TOP_K_PREDICTIONS = 5  # Number of top predictions to return
CONFIDENCE_THRESHOLD = 0.01  # Minimum confidence to display
