"""
Image preprocessing utilities using OpenCV.

Handles loading, resizing, color conversion, and preparing
images for inference with EfficientNetV2S.
"""

import cv2
import numpy as np
from tensorflow.keras.applications.efficientnet_v2 import preprocess_input

from config import MODEL_INPUT_SIZE


def load_and_preprocess(image_path: str) -> np.ndarray:
    """
    Load an image from disk, resize, and preprocess for EfficientNetV2S.

    Args:
        image_path: Path to the image file.

    Returns:
        Preprocessed numpy array of shape (1, 384, 384, 3).

    Raises:
        ValueError: If the image cannot be loaded.
    """
    image = cv2.imread(image_path)
    if image is None:
        raise ValueError(f"Unable to load image from: {image_path}")
    return _preprocess_array(image)


def load_and_preprocess_bytes(file_bytes: bytes) -> np.ndarray:
    """
    Load an image from raw bytes, resize, and preprocess for EfficientNetV2S.

    Args:
        file_bytes: Raw image bytes (e.g. from an uploaded file).

    Returns:
        Preprocessed numpy array of shape (1, 384, 384, 3).

    Raises:
        ValueError: If the bytes cannot be decoded as an image.
    """
    arr = np.frombuffer(file_bytes, dtype=np.uint8)
    image = cv2.imdecode(arr, cv2.IMREAD_COLOR)
    if image is None:
        raise ValueError("Unable to decode image from the provided bytes.")
    return _preprocess_array(image)


def _preprocess_array(image: np.ndarray) -> np.ndarray:
    """
    Internal helper: convert BGR → RGB, resize, expand dims,
    and apply EfficientNetV2S preprocessing.
    """
    # Convert BGR (OpenCV default) to RGB
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    # Resize to model input size
    resized = cv2.resize(image_rgb, MODEL_INPUT_SIZE, interpolation=cv2.INTER_AREA)

    # Expand to batch dimension and apply model-specific preprocessing
    batch = np.expand_dims(resized.astype("float32"), axis=0)
    return preprocess_input(batch)


def allowed_file(filename: str, allowed_extensions: set) -> bool:
    """Check if a filename has an allowed extension."""
    return "." in filename and filename.rsplit(".", 1)[1].lower() in allowed_extensions
