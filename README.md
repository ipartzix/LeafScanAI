# LeafScan AI

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11-blue?logo=python">
  <img src="https://img.shields.io/badge/PyTorch-Deep%20Learning-ee4c2c?logo=pytorch">
  <img src="https://img.shields.io/badge/TorchVision-Computer%20Vision-orange?logo=pytorch">
  <img src="https://img.shields.io/badge/OpenCV-Image%20Processing-green?logo=opencv">
  <img src="https://img.shields.io/badge/Scikit--Learn-Machine%20Learning-F7931E?logo=scikitlearn">
</p>

---

# Project Overview

**LeafScan AI** is a deep-learning-based crop disease detection system designed to identify diseases from crop leaf images.

The system accepts a leaf image either from an existing image file or through a webcam. The image is then passed through an image preprocessing pipeline before being analyzed by a trained **EfficientNet-B0** image classification model.

The model classifies the image into one of the supported crop disease categories and returns the predicted class along with a confidence score.

The project focuses specifically on **computer vision and deep learning for crop disease classification**. The previous IoT hardware and environmental sensor components have been removed from the current version of the project.

## Features

- Upload an existing leaf image or capture one using a webcam.
- Preprocess images for model inference.
- Predict crop disease classes and confidence scores.
- Maintain versioned model checkpoints.
- Designed for future comparison and selection of multiple deep-learning models.

## Tech Stack

- Python
- PyTorch
- TorchVision
- OpenCV
- scikit-learn
- uv

## Supported Crops

Corn, Potato, Rice, Tomato, and Wheat — 19 classification classes.

## Model Architecture

The current trained models use **EfficientNet-B0**.

| Model version | Architecture | Checkpoint |
|---|---|---|
| Version 1 | EfficientNet-B0 | `models/version_1/` |
| Version 2 | EfficientNet-B0 | `models/version_2/` |

### Multi-Model Direction

The project is designed to expand beyond a single architecture.

Potential future models:
- EfficientNet-B0
- ResNet
- MobileNet

A model selection and loading layer will allow the application to load the selected architecture and its corresponding checkpoint. This will also make model comparison easier.

*These additional architectures are planned, not yet implemented.*

## Project Structure

```text
LeafScanAI/
├── data/
├── docs/
│   ├── v1/
│   └── v2/
├── images/
├── models/
│   ├── version_1/
│   └── version_2/
├── notebooks/
├── src/
│   ├── input/
│   │   ├── camera.py
│   │   └── file_picker.py
│   ├── config.py
│   ├── main.py
│   ├── model_loader.py
│   ├── postprocess.py
│   ├── predictor.py
│   └── preprocess.py
├── pyproject.toml
├── uv.lock
└── README.md
```

## Application Workflow

```text
Image Input
    │
    ├── File Picker
    └── Camera
          │
          ▼
        main.py
          │
          ▼
     preprocess.py
          │
          ▼
    model_loader.py
          │
          ▼
      predictor.py
          │
          ▼
    postprocess.py
          │
          ▼
    Prediction Result
```

The input modules provide an image path to the shared inference pipeline. The model loader will manage the selected model architecture and checkpoint. <FileCite ref_id="turn6file0" />

## Setup

Install dependencies using [uv](https://docs.astral.sh/uv/):

```bash
uv sync
```

Run the application:

```bash
uv run python -m src.main
```

## Experimentation and Evaluation

Training notebooks and evaluation reports are maintained separately:

- `notebooks/` — Dataset analysis and model training.
- `docs/v1/` — Version 1 evaluation results.
- `docs/v2/` — Version 2 evaluation results.
- `models/` — Saved model checkpoints and class mappings.

## Development Roadmap

- [x] Dataset preparation and analysis
- [x] EfficientNet-B0 training experiments
- [x] Versioned model checkpoints
- [x] Classification reports and confusion matrices
- [ ] Verify and complete the modular inference pipeline
- [ ] Add multiple model architectures
- [ ] Implement model selection and comparison
- [ ] Add automated tests
- [ ] Explore ONNX-based inference optimization
- [ ] Build a deployment interface

## Project Scope

LeafScanAI focuses on developing an efficient, offline-capable crop leaf disease classification system using deep learning.

The project aims to build a modular inference pipeline that can process leaf images locally without depending on cloud-based prediction services.

### Key Objectives

- **Offline Inference:** Run disease predictions locally without requiring an internet connection.
- **Multiple Model Support:** Experiment with architectures such as EfficientNet-B0, ResNet, and MobileNet.
- **Model Optimization:** Evaluate model accuracy, size, inference latency, and memory consumption.
- **Image Input:** Support existing image selection and webcam-based image capture.
- **Prediction Results:** Display predicted disease classes and confidence scores.
- **Deployment Readiness:** Explore lightweight model formats such as ONNX for future deployment on resource-constrained devices.

The long-term vision is to make LeafScanAI suitable for offline use on mobile and other edge devices. Native mobile application development is outside the current implementation scope.

## Author

**Partha Paul**

GitHub: [@ipartzix](https://github.com/ipartzix)