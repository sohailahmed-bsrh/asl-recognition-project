# American Sign Language (ASL) Alphabet & Gesture Recognition System

[![TensorFlow](https://img.shields.io/badge/Framework-TensorFlow%202.x-FF6F00.svg)](https://www.tensorflow.org/)
[![OpenCV](https://img.shields.io/badge/Computer%20Vision-OpenCV%204.8-5C3EE8.svg)](https://opencv.org/)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-10B981.svg)](LICENSE)

<div align="center">
  <img src="https://raw.githubusercontent.com/sohailahmed-bsrh/myportfolio/main/assets/images/thumbnail/asl-recognition.jpeg" width="850" alt="ASL Recognition Preview" style="border-radius: 8px; box-shadow: 0 4px 16px rgba(0,0,0,0.2);"/>
</div>

## System Overview
The **American Sign Language (ASL) Recognition System** is an assistive computer vision and deep learning platform designed to bridge communication barriers between the deaf and hard-of-hearing community and non-signers. Utilizing a custom Convolutional Neural Network (CNN) trained across thousands of hand gesture samples, the system translates real-time camera feeds into discrete alphabetical letters (A-Z) with high classification confidence.

---

## Architectural Workflow & Model Pipeline

```mermaid
flowchart LR
    A[Live Camera Video Stream] --> B[Region-of-Interest ROI Hand Extraction]
    B --> C[Grayscale Conversion & Histogram Equalization]
    C --> D[Deep Convolutional Neural Network 4 Conv Blocks]
    D --> E[Softmax Categorical Letter Probability]
    E --> F[Real-Time Visual Overlay & Spoken Feedback]
```

---

## Verified Model Training & Prediction Screenshots

<div align="center">
  <table>
    <tr>
      <td width="50%" align="center">
        <img src="Screenshots/accuracy.png" width="100%" alt="Model Training & Validation Accuracy"/>
        <br/><b>Figure 1: Training & Validation Accuracy Across Epochs</b>
      </td>
      <td width="50%" align="center">
        <img src="Screenshots/validation_loss.png" width="100%" alt="Model Validation Loss"/>
        <br/><b>Figure 2: Categorical Cross-Entropy Loss Convergence</b>
      </td>
    </tr>
    <tr>
      <td width="50%" align="center">
        <img src="Screenshots/predicted_B.png" width="100%" alt="Predicted Letter B"/>
        <br/><b>Figure 3: Live Hand Pose Classification (Letter B)</b>
      </td>
      <td width="50%" align="center">
        <img src="Screenshots/predicted_c.png" width="100%" alt="Predicted Letter C"/>
        <br/><b>Figure 4: Live Hand Pose Classification (Letter C)</b>
      </td>
    </tr>
  </table>
</div>

---

## Neural Network Topology

| Layer Type | Dimensions / Filters | Kernel Size | Activation | Output Dimension |
|---|---|---|---|---|
| Input Layer | 1 Channel Grayscale | - | - | (64, 64, 1) |
| Conv2D + BatchNorm | 32 Filters | 3 x 3 | ReLU | (64, 64, 32) |
| MaxPooling2D | Pool 2 x 2 | - | - | (32, 32, 32) |
| Conv2D + BatchNorm | 64 Filters | 3 x 3 | ReLU | (32, 32, 64) |
| MaxPooling2D | Pool 2 x 2 | - | - | (16, 16, 64) |
| Conv2D + Dropout (0.25) | 128 Filters | 3 x 3 | ReLU | (16, 16, 128) |
| Flatten & Dense | 256 Neurons | - | ReLU | (256,) |
| Dropout (0.50) & Dense | 26 Alphabet Classes | - | Softmax | (26,) |

---

## Local Deployment & Execution

```bash
git clone https://github.com/sohailahmed-bsrh/asl-recognition-project.git
cd asl-recognition-project
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

---

## Author & Engineering Profile

<div align="center">
  <img src="https://avatars.githubusercontent.com/u/359389843?v=4" width="115" height="115" style="border-radius: 50%; border: 3px solid #FF6F00;" alt="Sohail Ahmed"/>
  <br/>
  <h3>Sohail Ahmed</h3>
  <p><strong>AI Engineer | Machine Learning Specialist | Full-Stack AI Developer</strong></p>
  <p>Specialized in computer vision pipelines, deep neural architectures, and scalable machine learning systems.</p>

  <p>
    <a href="https://github.com/sohailahmed-bsrh" target="_blank">
      <img src="https://img.shields.io/badge/GitHub-sohailahmed--bsrh-181717?style=flat-square&logo=github" alt="GitHub"/>
    </a>
    <a href="https://sohailahmed-bsrh.github.io/myportfolio/" target="_blank">
      <img src="https://img.shields.io/badge/Portfolio-Live%20Website-0284C7?style=flat-square&logo=google-chrome&logoColor=white" alt="Portfolio"/>
    </a>
    <a href="https://wa.me/923295619719" target="_blank">
      <img src="https://img.shields.io/badge/WhatsApp-%2B92%20329%205619719-25D366?style=flat-square&logo=whatsapp" alt="WhatsApp"/>
    </a>
    <a href="mailto:bsrh.tech@gmail.com">
      <img src="https://img.shields.io/badge/Email-bsrh.tech%40gmail.com-EA4335?style=flat-square&logo=gmail" alt="Email"/>
    </a>
  </p>
</div>

---

### License
This repository is licensed under the [MIT License](LICENSE) - free for educational, commercial, and research benchmarking.
