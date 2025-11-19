# Training Custom Gesture Recognition Models

This guide explains how to train custom machine learning models for gesture recognition.

## Overview

The AI Sign Language Translator supports two recognition modes:
1. **Rule-based**: Uses geometric features (default)
2. **ML-based**: Uses trained machine learning models

This guide covers creating custom ML models.

## Prerequisites

- Python 3.10+
- scikit-learn
- TensorFlow (optional, for deep learning)
- Training data (gesture samples)

## Data Collection

### Step 1: Collect Samples

Use the built-in snapshot feature to collect gesture samples:

1. Start the application
2. Make a gesture
3. Take snapshot (📷 button)
4. Repeat 50-100 times per gesture
5. Vary hand positions, angles, lighting

### Step 2: Label Data

Organize snapshots into folders by gesture:
```
training_data/
  ├── A/
  │   ├── sample_001.png
  │   ├── sample_002.png
  │   └── ...
  ├── B/
  │   ├── sample_001.png
  │   └── ...
  └── ...
```

## Training Process

### Extract Features

```python
from ai_sign_translator.core.hand_detector import HandDetector
import cv2
import numpy as np

detector = HandDetector()
features_list = []
labels_list = []

for gesture_folder in gesture_folders:
    for image_file in gesture_folder.images:
        frame = cv2.imread(image_file)
        landmarks, _ = detector.detect(frame)

        if landmarks:
            features = detector.extract_landmarks(landmarks[0])
            normalized = detector.normalize_landmarks(features)

            features_list.append(normalized.flatten())
            labels_list.append(gesture_folder.name)

X = np.array(features_list)
y = np.array(labels_list)
```

### Train Classifier

```python
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import pickle

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Evaluate
accuracy = model.score(X_test, y_test)
print(f"Accuracy: {accuracy*100:.2f}%")

# Save model
with open('gesture_model.pkl', 'wb') as f:
    pickle.dump(model, f)
```

### Use Custom Model

1. Save model file (.pkl)
2. Open Settings → Recognition
3. Enable "Enable ML Model"
4. Browse to your model file
5. Save and restart

## Best Practices

1. **Data Quality**
   - Collect diverse samples
   - Vary lighting, angles, backgrounds
   - Include edge cases
   - Balance classes (equal samples per gesture)

2. **Feature Engineering**
   - Normalize landmarks
   - Use relative positions
   - Include finger angles
   - Add temporal features for dynamic gestures

3. **Model Selection**
   - Random Forest: Good baseline
   - SVM: High accuracy
   - Neural Networks: Best for complex gestures
   - Consider inference speed

4. **Validation**
   - Use cross-validation
   - Test with new users
   - Measure real-world performance
   - Iterate based on feedback

## Advanced: Deep Learning

For more complex gesture recognition, use TensorFlow:

```python
import tensorflow as tf

model = tf.keras.Sequential([
    tf.keras.layers.Dense(128, activation='relu', input_shape=(63,)),
    tf.keras.layers.Dropout(0.3),
    tf.keras.layers.Dense(64, activation='relu'),
    tf.keras.layers.Dropout(0.3),
    tf.keras.layers.Dense(num_classes, activation='softmax')
])

model.compile(
    optimizer='adam',
    loss='sparse_categorical_crossentropy',
    metrics=['accuracy']
)

model.fit(X_train, y_train, epochs=50, validation_split=0.2)
model.save('gesture_model.h5')
```

## Troubleshooting

**Low accuracy:**
- Collect more data
- Improve data quality
- Try different models
- Add more features

**Slow inference:**
- Use simpler models
- Reduce feature dimensions
- Optimize preprocessing

**Overfitting:**
- Add more training data
- Use regularization
- Simplify model
- Use data augmentation

---

For questions, open an issue on GitHub.
