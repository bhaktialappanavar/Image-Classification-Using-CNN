# Image Classification using CNN

A deep learning project that classifies images into 10 different categories using a Convolutional Neural Network (CNN) trained on the CIFAR-10 dataset. The project also includes a Tkinter-based desktop application that allows users to upload images and view their predicted categories.

## Overview

This project uses a CNN to recognize and classify images belonging to the CIFAR-10 dataset. It covers the complete machine learning workflow, from loading and preprocessing image data to model training, evaluation, saving, and prediction.

A simple graphical user interface (GUI) is developed using Tkinter to make image classification easier.

## Features

- CIFAR-10 dataset loading and preprocessing.
- Image normalization and one-hot encoding.
- CNN model development using Keras.
- Model training and evaluation.
- Saving the trained model in Keras format.
- Prediction on custom images.
- Tkinter GUI for uploading and classifying images.

## Dataset

The project uses the CIFAR-10 dataset, which contains 60,000 colour images of size 32 × 32 pixels.

| Dataset | Number of Images |
|---|---:|
| Training | 50,000 |
| Testing | 10,000 |
| Total | 60,000 |

The dataset contains 10 classes:

1. Airplane
2. Automobile
3. Bird
4. Cat
5. Deer
6. Dog
7. Frog
8. Horse
9. Ship
10. Truck

The dataset is automatically downloaded through Keras.

## CNN Architecture

The Convolutional Neural Network consists of the following layers:

- Conv2D – Extracts image features.
- Dropout – Helps reduce overfitting.
- Conv2D – Learns additional image features.
- MaxPooling2D – Reduces feature-map dimensions.
- Flatten – Converts feature maps into a one-dimensional vector.
- Dense – Performs classification-related learning.
- Dropout – Helps reduce overfitting.
- Dense with Softmax – Produces probabilities for the 10 classes.

### Optimizer

- SGD (Stochastic Gradient Descent)
- Momentum: 0.9
- Learning rate: 0.01

### Loss Function

Categorical Crossentropy

## Technologies Used

- Python
- TensorFlow
- Keras
- NumPy
- Matplotlib
- Pillow (PIL)
- Tkinter
- Jupyter Notebook

## Project Structure

```text
Image_Classification_CNN/
│
├── notebooks/
│   └── image_classification.ipynb
│
├── models/
│   └── model.keras
│
├── test_images/
│   ├── cat.jpg
│   └── dog.jpg
│
├── gui.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/bhaktialappanavar/Image-Classification-Using-CNN.git
```

### 2. Navigate to the project directory

```bash
cd Image_Classification_CNN
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python gui.py
```

**Note:** The trained model must be available at `models/model.keras` before launching the GUI. If it is not included in the repository, train the model using the notebook first.

## How to Use

1. Run `gui.py`.
2. Click the **Upload an image** button.
3. Select an image from your computer.
4. The selected image will appear in the application.
5. Click **Classify Image**.
6. View the predicted image category.

## Learning Outcomes

- Understanding image classification using deep learning.
- Working with the CIFAR-10 dataset.
- Building a CNN using Keras.
- Image preprocessing and normalization.
- Training and evaluating a neural network.
- Loading saved models for prediction.
- Developing a desktop GUI using Tkinter.

## Future Improvements

- Improve classification accuracy through model experimentation.
- Enhance the GUI design and user experience.
- Display prediction confidence.
- Support batch image classification.

## Acknowledgements

- CIFAR-10 dataset.
- DataFlair tutorial: Deep Learning Project in Python with Keras.
- TensorFlow and Keras documentation.

---

**Developed as a hands-on Deep Learning and Image Classification project using Python.**