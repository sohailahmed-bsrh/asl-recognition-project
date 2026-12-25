<div align="center">

<img src="https://github.com/sohailahmed-bsrh.png" width="120" alt="Sohail Ahmed GitHub avatar" />

# American Sign Language Alphabet Recognition

<img src="https://readme-typing-svg.herokuapp.com?font=Inter&weight=700&size=22&duration=2800&pause=900&color=4F46E5&center=true&vCenter=true&width=760&lines=Computer+Vision+%7C+Keras;Live+Webcam+Gesture+Classification;ASL+Alphabet+and+Text+Composition" alt="Animated project summary" />

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-Keras-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white)](https://www.tensorflow.org/)
[![OpenCV](https://img.shields.io/badge/OpenCV-Webcam%20Inference-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)](https://opencv.org/)

</div>

---

## Project overview

This project runs a trained Keras image classifier on a live webcam feed to recognize static ASL alphabet hand shapes. It overlays the current label and confidence on the camera preview and builds a short text string from stable predictions.

The included application covers the alphabet plus the model labels `space`, `del`, and `nothing`. It is a learning and demonstration tool for static alphabet recognition; it does not translate continuous signing, facial expression, or ASL grammar.

## What it does

- Loads the saved Keras model and opens the default camera (`VideoCapture(0)`).
- Mirrors the webcam image and classifies a 224 × 224 hand region of interest.
- Shows the predicted label, confidence, and a short text buffer in an OpenCV window.
- Adds a character after a stable prediction above 90% confidence; `space` and `del` edit the text buffer.
- Includes a notebook, training and evaluation images, and the saved model artifact.

## Project layout

```text
.
├── application/
│   ├── app.py                  # Webcam inference application
│   ├── asl_model (3).keras     # Saved Keras classifier
│   └── screenshots/            # Training and inference examples
├── notebooks/
│   └── ASL_Alphabets.ipynb     # Model exploration and training workflow
├── app.py                      # Compatibility entry point
├── requirements.txt
├── .gitignore
└── README.md
```

## Screenshots

<table>
  <tr>
    <td align="center"><b>Training metrics</b><br><img src="application/screenshots/model_training.png" width="420" alt="Model training metrics" /></td>
    <td align="center"><b>Validation accuracy</b><br><img src="application/screenshots/accuracy.png" width="420" alt="Validation accuracy" /></td>
  </tr>
  <tr>
    <td align="center"><b>Validation loss</b><br><img src="application/screenshots/validation_loss.png" width="420" alt="Validation loss" /></td>
    <td align="center"><b>Live camera prediction</b><br><img src="application/screenshots/webcameras_test.png" width="420" alt="Webcam prediction example" /></td>
  </tr>
  <tr>
    <td align="center"><b>Example letter prediction</b><br><img src="application/screenshots/predicted_B.png" width="420" alt="Predicted B sign" /></td>
    <td align="center"><b>Classification report</b><br><img src="application/screenshots/classification_f.png" width="420" alt="Classification report" /></td>
  </tr>
</table>

## Run locally

Use Python 3.10 or newer and connect a webcam before launching the app.

```bash
git clone https://github.com/sohailahmed-bsrh/asl-recognition-project.git
cd asl-recognition-project
python -m venv .venv
```

Activate the environment, then install the dependencies and start the app:

```bash
# Windows PowerShell
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python application/app.py
```

The root `app.py` remains available as a compatibility entry point for existing launch configurations.

### Controls

| Key | Action |
| --- | --- |
| `C` | Clear the composed text |
| `Q` | Close the camera windows and quit |

If the camera does not open, close other apps using it or update `cv2.VideoCapture(0)` in `application/app.py` to the camera index available on your machine.

## Dataset and notebook

The notebook documents the project workflow. The referenced ASL Alphabet dataset is available from [Kaggle](https://www.kaggle.com/datasets/grassknoted/asl-alphabet); review its terms before using the data in another project.

## Author

**Sohail Ahmed** · AI and Data Science

[Portfolio](https://sohail.devsil.com) · [GitHub](https://github.com/sohailahmed-bsrh) · [LinkedIn](https://linkedin.com/in/sohail-ahmed-dev)