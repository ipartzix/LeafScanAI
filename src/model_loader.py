
# ==============================================================================
# Standard Library Imports
# ==============================================================================

import json

# ==============================================================================
# Third-Party Library Imports
# ==============================================================================

import torch
import torch.nn as nn
from torchvision import models

# ==============================================================================
# Local Application Imports
# ==============================================================================

from src.config import (
    MODEL_PATH,
    CLASS_NAMES_PATH,
    DEVICE,
)


# ==============================================================================
# Load Class Names
# ==============================================================================

def load_class_names():
    """Load class names from JSON file."""

    with open(CLASS_NAMES_PATH, "r", encoding="utf-8") as file:
        class_names = json.load(file)

    if not isinstance(class_names, list) or not class_names:
        raise ValueError("Invalid class names JSON.")

    return class_names


# ==============================================================================
# Build EfficientNet-B0 Model
# ==============================================================================

def build_model(num_classes):
    """Create EfficientNet-B0 architecture."""

    model = models.efficientnet_b0(weights=None)

    model.classifier = nn.Sequential(
        nn.Dropout(p=0.2),
        nn.Linear(
            model.classifier[1].in_features,
            num_classes
        )
    )

    return model


# ==============================================================================
# Load Trained Model
# ==============================================================================

def load_model():

    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"Model file not found: {MODEL_PATH}"
        )

    if not CLASS_NAMES_PATH.exists():
        raise FileNotFoundError(
            f"Class names file not found: {CLASS_NAMES_PATH}"
        )

    class_names = load_class_names()

    model = build_model(len(class_names))

    checkpoint = torch.load(
        MODEL_PATH,
        map_location=DEVICE,
        weights_only=True
    )

    # Support both checkpoint formats.
    if isinstance(checkpoint, dict) and "state_dict" in checkpoint:
        state_dict = checkpoint["state_dict"]
    else:
        state_dict = checkpoint

    # Load trained parameters.
    model.load_state_dict(state_dict, strict=True)

    model.to(DEVICE)
    model.eval()

    return model, class_names
