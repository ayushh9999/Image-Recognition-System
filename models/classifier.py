"""
Image Classification Model using EfficientNetV2S (pre-trained on ImageNet).

EfficientNetV2S achieves ~83.9% top-1 accuracy on ImageNet —
a significant upgrade over MobileNetV2 (71.3%).

Returns the model's top prediction with a cleanly formatted label.
"""

import numpy as np
import tensorflow as tf
from tensorflow.keras.applications import EfficientNetV2S
from tensorflow.keras.applications.efficientnet_v2 import (
    preprocess_input,
    decode_predictions,
)

from config import MODEL_INPUT_SIZE, TOP_K_PREDICTIONS


def _clean_label(raw_name: str) -> str:
    """Turn an ImageNet class name like 'space_heater' into 'Space Heater'."""
    return raw_name.replace("_", " ").title()


class ImageClassifier:
    """Wraps a pre-trained EfficientNetV2S model for image classification."""

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._model = None
        return cls._instance

    def _load_model(self):
        if self._model is None:
            print("[INFO] Loading EfficientNetV2S model (this may take a moment)...")
            self._model = EfficientNetV2S(
                weights="imagenet",
                include_top=True,
                input_shape=(*MODEL_INPUT_SIZE, 3),
            )
            dummy = np.zeros((1, *MODEL_INPUT_SIZE, 3))
            self._model.predict(dummy, verbose=0)
            print("[INFO] Model loaded and warmed up successfully.")

    @property
    def model(self):
        self._load_model()
        return self._model

    def predict(self, preprocessed_image: np.ndarray) -> dict:
        """
        Run inference and return the top prediction.

        Returns:
            dict with keys: label, confidence, summary
            e.g. {"label": "Space Heater", "confidence": 84.7,
                  "summary": "This is a Space Heater"}
        """
        predictions = self.model.predict(preprocessed_image, verbose=0)
        decoded = decode_predictions(predictions, top=1)[0]

        _, raw_name, score = decoded[0]
        label = _clean_label(raw_name)
        confidence = round(float(score) * 100, 1)

        # Natural-language summary based on confidence level
        if confidence >= 75:
            summary = f"This is a {label}"
        elif confidence >= 40:
            summary = f"This looks like a {label}"
        else:
            summary = f"This might be a {label}"

        return {
            "label": label,
            "confidence": confidence,
            "summary": summary,
        }


# Module-level convenience instance
classifier = ImageClassifier()
