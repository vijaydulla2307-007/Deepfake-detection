# Deepfake Detection Tool

## 1. Project Overview

The Deepfake Detection Tool is an experimental image classification project built using a Convolutional Neural Network (CNN). It classifies uploaded images as REAL or FAKE and displays the model's prediction score.

This project demonstrates basic deep learning, image preprocessing, model training, evaluation, and deployment using Streamlit.

## 2. Project Scope

The main objectives are:

* Prepare and preprocess images for classification.
* Build and train a CNN model.
* Evaluate the model using a test dataset.
* Develop a simple interface for image uploads and predictions.
* Display training results and evaluation graphs.

## 3. Technologies Used

* Python
* TensorFlow and Keras
* NumPy
* Pillow
* Streamlit
* Matplotlib
* Scikit-learn

## 4. Model Details

* Model: Convolutional Neural Network (CNN)
* Input image size: 128 × 128 pixels
* Training images: 80
* Testing images: 20
* Training epochs: 10
* Observed test accuracy: 70%

**Important:** The dataset contains only 100 images, and its labels have not been independently verified. The test set contains only 20 images. The reported accuracy is an experimental result and does not establish reliable deepfake detection performance.

## 5. Features

* Upload an image through a web interface.
* Classify an image as REAL or FAKE.
* Display the model's prediction score.
* View training accuracy and loss graphs.
* Review evaluation metrics.

## 6. Project Structure

```text
codtech-deepfake-detection/
├── app.py
├── requirements.txt
├── README.md
├── models/
│   └── deepfake_cnn_model.keras
└── results/
    ├── training_history.csv
    ├── test_metrics.csv
    ├── accuracy_curve.png
    └── loss_curve.png
```

## 7. Installation and Execution

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

The application opens in a browser where users can upload an image and view the model's prediction.

## 8. Results

The model was trained for 10 epochs using 80 training images and evaluated using 20 test images. The observed test accuracy was 70%.

The `results/` directory contains the training history, evaluation metrics, accuracy curve, and loss curve.

These results are preliminary and should not be treated as evidence of reliable deepfake detection.

## 9. Screenshots and Output Images

Add screenshots of:

* The application interface.
* An uploaded image.
* A displayed prediction.
* The training accuracy and loss graphs.

Store the screenshots in a folder named `screenshots/` and upload them to this repository.

## 10. Limitations and Disclaimer

This project is an educational demonstration, not a reliable forensic deepfake detector.

The model was trained on a small dataset of 100 images with labels that have not been independently verified. Its test set contains only 20 images. Therefore, its predictions and reported accuracy are not reliable evidence that an image is real or manipulated.

A larger, representative, independently verified dataset and more rigorous testing are required to evaluate real-world performance.

## 11. Internship Details

* **Organization:** CODTECH
* **Domain:** Data Science
* **Intern ID:** CITS9000
* **Intern Name:** Sai Akshay Kumar Bezwada
* **Internship Duration:** 8 weeks
* **Project Number:** 26
* **Project Name:** Deepfake Detection Tool
