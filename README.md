# AI-Based Phishing Website Detection

## Project Overview
AI-Based Phishing Website Detection is a machine learning project designed to identify phishing and legitimate websites by analysing URL features.

The system helps users identify potentially harmful websites and improves online security.

## Objectives
- Detect phishing websites using Machine Learning.
- Identify suspicious URL patterns.
- Classify URLs as Phishing or Legitimate.
- Provide a simple and user-friendly interface.

## Technologies Used
- Python
- Flask
- Machine Learning
- Random Forest Classifier
- HTML
- CSS
- Pandas
- Scikit-learn

## Features
- URL-based phishing detection.
- Automatic URL feature extraction.
- Machine Learning-based prediction.
- Risk level indication.
- Scan history.
- User-friendly web interface.

## Project Structure
- app.py – Main Flask application.
- train_model.py – Model training.
- feature_extraction.py – URL feature extraction.
- model.pkl – Trained machine learning model.
- dataset/ – Dataset files.
- templates/ – HTML files.
- static/ – CSS files.

## How to Run the Project

1. Clone the repository.
2. Install the required dependencies.
3. Run the Flask application.
4. Open the application in your browser.

## Installation

```bash
pip install -r requirements.txt
```

## Run

```bash
python app.py
```

Open your browser and visit:

http://127.0.0.1:5000

## Machine Learning Model
The project uses a Random Forest Classifier to analyse URL features and predict whether a website is potentially phishing or legitimate.

## Future Enhancements
- Improve model accuracy.
- Add real-time threat intelligence.
- Enhance URL analysis.
- Deploy the application online.

## Author
B.Tech Computer Science Engineering Student
