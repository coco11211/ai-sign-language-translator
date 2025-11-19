# Machine Learning Models

This directory contains trained gesture recognition models.

## Model Types

### Rule-Based (Default)
The application uses rule-based gesture recognition by default, which doesn't require trained models.

### ML-Based (Optional)
Train custom models using the training guide in `docs/TRAINING_GUIDE.md`.

## Supported Formats

- **scikit-learn**: `.pkl` files
- **TensorFlow/Keras**: `.h5` files
- **TensorFlow SavedModel**: `.pb` files
- **ONNX**: `.onnx` files

## Usage

1. Train your model following the training guide
2. Save the model file here
3. Open Settings → Recognition
4. Enable "Enable ML Model"
5. Browse to your model file
6. Save settings

## Model Requirements

Your model should:
- Accept 63-dimensional input (21 landmarks × 3 coordinates)
- Output gesture class predictions
- Include probability/confidence scores
- Be compatible with scikit-learn's predict/predict_proba API

## Pre-trained Models

Pre-trained models may be available from:
- GitHub releases
- Community contributions
- Research papers

Always validate model performance before production use.
