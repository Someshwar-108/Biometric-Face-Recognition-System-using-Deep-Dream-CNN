# Biometric Face Recognition System using Deep Dream and CNN

[![Python](https://img.shields.io/badge/Python-3.8+-green.svg)](https://www.python.org/)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-2.x-orange.svg)](https://www.tensorflow.org/)
[![License](https://img.shields.io/badge/License-GPL--2.0-blue.svg)](LICENSE)

A biometric face recognition system that combines **Deep Dream** and **Convolutional Neural Networks (CNN)** to identify and verify individuals based on their facial features. The system uses Deep Dream to enhance and alter visual patterns in face images, improving security and accuracy of the biometric authentication pipeline. The project includes dataset creation tools, CNN training, and a web-based **Smart Attendance Management System (SAMS)** for real-time attendance posting.

---

## Team Members

| Name | PRN | Role |
|------|-----|------|
| Aniket Arun Ghorpade | 1032190043 | Project Member |
| Someshwar Rameshwar Landge | 1032190689 | Project Member |
| Hitesh Pravin Khutade | 1032190703 | Project Member |
| Abhilash Pravin Alshi | 1032190720 | Project Member |

**Project Guide:** Prof. Vandana Jagtap  
**Institution:** School of Computer Engineering & Technology, MIT World Peace University, Pune, India  
**Academic Year:** 2022–2023

---

## Abstract

This paper explores the use of **Deep Dream**, a computer vision algorithm that uses deep learning neural networks to find and enhance different patterns in images, to increase the security of face recognition biometric authentication systems. The motive of the system is to identify and verify individuals based on their facial features. This paper addresses both security aspects and the accuracy and efficiency of the system.

In this system, we use a **CNN model** for face recognition together with the **Deep Dream** concept. By applying Deep Dream to existing face images in the training dataset, new images with altered visual features can be produced. This system has many applications in areas such as law enforcement, access control, border security, and identity management. Using Deep Dream concepts in biometric face recognition increases both security and accuracy.

*— From the project report and research paper*

---

## Keywords

Deep Dream, Deep Learning, Biometric System, CNN, ResNet512, VGG16, Security

---

## Methodology

The system follows this workflow:

1. **Input Images** → Raw face images captured via webcam
2. **Deep Dream Algorithm** → Enhances and alters patterns in images (using pretrained models such as InceptionV3 or VGG16)
3. **Dataset Creation** → Build training dataset from Deep Dream–processed images
4. **CNN Training** → Train custom CNN for face recognition
5. **Prediction** → Identify and verify individuals in real time

---

## Features

- **Deep Dream Integration**: Enhance face images using Deep Dream to improve robustness and security
- **Dataset Creation**: Capture face images via webcam with Haar cascade detection; store as 100×100 grayscale crops
- **Data Pipeline**: Convert images to CSV and merge into a single training dataset
- **CNN Model**: Custom architecture with Conv2D, Batch Normalization, Max Pooling, Dropout, and Dense layers
- **Data Augmentation**: Rotation, shift, shear, zoom for improved generalization
- **Web Application**: Flask-based SAMS with live webcam feed and automatic attendance posting
- **Database**: SQLite storage for attendance records (RollNo, P1–P7 periods)

---

## Project Structure

```
├── CNN.ipynb                 # CNN training pipeline
├── Data_Analysis.ipynb       # EDA & PCA visualization
├── Dataset_In_3D.csv         # PCA 3D projection output
├── requirements.txt          # Python dependencies
├── README.md
├── LICENSE
│
├── models/                   # Trained models (place face_model_final.h5 here)
│
├── Dataset_Creation/
│   ├── Create_dataset.py     # CLI: capture images (100×100 face crop)
│   ├── Create_dataset.ipynb  # Interactive dataset creation
│   ├── convert_to_csv.ipynb  # Images → CSV → merged_data.csv
│   ├── haarcascade_frontalface_default.xml
│   ├── merged_data.csv       # Training data
│   └── Datasets/             # Raw images (Datasets/<name>/*.jpg)
│
├── Web/                      # Flask SAMS application
│   ├── app.py                # Main Flask app
│   ├── camera.py             # Video stream handling
│   ├── testing.py            # Attendance database logic
│   ├── config.py             # Class index → roll number mapping
│   ├── init_db.py            # Database initialization
│   └── templates/            # HTML templates (index.html, submit.htm)
│
├── Report/                   # Project documentation
│   ├── B67_Capstone_Synopsis.pdf
│   ├── B67_End_Term_PPT.pdf
│   └── Final Capstone Report_.docx
│
├── Research Paper/           # Published research
│   └── Biometric Face Recognition System using Deep Dream and CNN_IJISAE.pdf
│
└── docs/
    └── PROJECT_ANALYSIS.md   # Technical notes & fix log
```

---

## Setup & Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd "Biometric Face Recognition System using Deep Dream & CNN"
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

**Dependencies:** TensorFlow, OpenCV, Flask, Pandas, NumPy, scikit-learn, Matplotlib, Pillow, tqdm, seaborn, plotly

### 3. Initialize the database (for Web app)

```bash
cd Web
python init_db.py
```

### 4. Place the trained model

Copy your trained `face_model_final.h5` into the `models/` folder, or set the environment variable:

```bash
set FACE_MODEL_PATH=C:\path\to\face_model_final.h5
```

### 5. Configure class mapping

Edit `Web/config.py` to map CNN class indices (0, 1, 2, …) to your student roll numbers and display names.

---

## Usage

### Workflow

1. **Create Dataset**: Run `Create_dataset.py` or `Create_dataset.ipynb` from `Dataset_Creation/`  
   - Prompts for name and number of images  
   - Saves 100×100 face crops to `Datasets/<name>/`

2. **Convert to CSV**: Run `convert_to_csv.ipynb` from `Dataset_Creation/`  
   - Reads images from `Datasets/`  
   - Produces `merged_data.csv` (Target_name + pixel columns)

3. **Train CNN**: Run `CNN.ipynb` from project root  
   - Loads `Dataset_Creation/merged_data.csv`  
   - Trains CNN with augmentation  
   - Saves best model to `models/`

4. **Run Web App**:
   ```bash
   cd Web
   python app.py
   ```
   Open http://127.0.0.1:5000 in a browser. The app captures video for 6 seconds, detects faces, predicts identity, and posts attendance for the current period.

### Period Schedule (configurable in `Web/testing.py`)

| Period | Time |
|--------|------|
| P1 | 09:30 – 10:20 |
| P2 | 10:21 – 11:10 |
| P3 | 11:21 – 12:10 |
| P4 | 12:11 – 13:00 |
| P5 | 14:00 – 14:50 |
| P6 | 14:51 – 15:40 |
| P7 | 15:41 – 16:30 |

---

## CNN Architecture

The CNN uses the following layers:

- **Convolutional Layer**: Extracts features (edges, gradients) from the input image
- **Batch Normalization**: Standardizes inputs and stabilizes training
- **Max Pooling**: Reduces spatial size and extracts dominant features
- **Dropout**: Reduces overfitting by randomly deactivating neurons
- **Fully Connected Layer**: Combines high-level features for classification (SoftMax)

**Input:** 100×100×1 grayscale | **Output:** num_classes (softmax)

---

## Research Publication

This work has been published in:

> **Biometric Face Recognition System using Deep Dream and CNN**  
> Vandana Jagtap, Uma Pujeri, Pallavi Parlewar, Someshwar Landge, Aniket Ghorpade, Abhilash Alshi, Hitesh Khutade  
> *International Journal of Intelligent Systems and Applications in Engineering (IJISAE)*, 2023, 11(10s), 145–154  
> ISSN: 2147-6799 | [www.ijisae.org](https://www.ijisae.org)

---

## Related References

- IEEE paper: [Smart Attendance Management System Based on Face Recognition Using CNN](https://ieeexplore.ieee.org/abstract/document/9242847) (HYDCON 2020) – DOI: 10.1109/HYDCON48903.2020.9242847

---

## License

This project is licensed under the GPL-2.0 License. See [LICENSE](LICENSE) for details.
