import pickle
import numpy as np
from flask import Flask, render_template, request

# Create Flask application
application = Flask(__name__)

# Load the trained model
with open('heart_model.pkl', 'rb') as file:
    model = pickle.load(file)

# Load the scaler
with open('scaler.pkl', 'rb') as file:
    scaler = pickle.load(file)


# Home page
@application.route('/')
def home():
    return render_template('index.html')


# Prediction route
@application.route('/predict', methods=['POST'])
def predict():

    # Get input values from HTML form
    age = float(request.form['age'])
    sex = float(request.form['sex'])
    cp = float(request.form['cp'])
    trestbps = float(request.form['trestbps'])
    chol = float(request.form['chol'])
    fbs = float(request.form['fbs'])
    restecg = float(request.form['restecg'])
    thalach = float(request.form['thalach'])
    exang = float(request.form['exang'])
    oldpeak = float(request.form['oldpeak'])
    slope = float(request.form['slope'])
    ca = float(request.form['ca'])
    thal = float(request.form['thal'])

    # Arrange inputs in the original column order
    input_data = np.array([[
        age, sex, cp, trestbps, chol, fbs,
        restecg, thalach, exang, oldpeak,
        slope, ca, thal
    ]])

    # Scale the input data
    input_scaled = scaler.transform(input_data)

    # Make prediction
    prediction = model.predict(input_scaled)[0]

    if prediction == 1:
        result = "Positive class predicted"
    else:
        result = "Negative class predicted"

    return render_template('result.html', prediction=result)


# Run the Flask application
if __name__ == '__main__':
    application.run(debug=True)
