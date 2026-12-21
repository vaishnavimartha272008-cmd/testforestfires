# ❤️ Heart Disease Prediction Using Machine Learning

## 📌 Project Overview

This project uses Machine Learning to predict the presence or absence of heart disease based on health-related features from the Cleveland Heart Disease dataset.

A Logistic Regression model was trained and integrated with a Flask web application to allow users to enter feature values and view a model prediction.

## 🎯 Objectives

- Explore and analyze heart disease data.
- Perform data cleaning and preprocessing.
- Train and compare multiple Machine Learning algorithms.
- Evaluate model performance.
- Develop an interactive web application using Flask.

## 🛠️ Technologies Used

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- Flask
- HTML, CSS and JavaScript

## 📊 Machine Learning Models

The following models were trained and evaluated:

1. Logistic Regression
2. Decision Tree Classifier
3. Random Forest Classifier

### Model Performance

| Model | Accuracy |
|---|---:|
| Logistic Regression | 86.67% |
| Decision Tree | 75.00% |
| Random Forest | 85.00% |

Logistic Regression was selected for the Flask application based on its performance on the test dataset.

## ✨ Features

- Interactive healthcare-themed interface.
- Input form with 13 dataset features.
- Data scaling using StandardScaler.
- Prediction using the trained Logistic Regression model.
- Separate prediction result page.
- Responsive frontend design.

## 📁 Project Structure

```text
Heart_Disease_Prediction/
│
├── application.py
├── heart_model.pkl
├── scaler.pkl
├── requirements.txt
├── README.md
│
├── templates/
│   ├── index.html
│   └── result.html
│
└── static/
    └── style.css
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd lab-flask-main/Heart_Disease_Prediction
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Flask application

```bash
python application.py
```

### 5. Open in browser

```text
http://127.0.0.1:5000
```

## 📈 Model Evaluation

The models were evaluated using:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix

## ⚠️ Disclaimer

This project is developed for educational and demonstration purposes only. Its predictions are not medical diagnoses and should not be used to make healthcare decisions.

## 👩‍💻 Author

Developed as a Machine Learning and Flask web application project.