<<<<<<< HEAD
# House Price Predictor

A machine learning app that estimates house prices in Ames, Iowa (USA).

![App screenshot](screenshot.png)

## What it does
Enter 5 key features of a house (quality, living area, garage, year built, basement area) and the model predicts its price.

## How it works
- Dataset: Kaggle "House Prices - Advanced Regression Techniques"
- Cleaning: removed columns with mostly missing values, filled the rest with the median
- Model: Random Forest Regressor
- Result: Mean Absolute Error of about $19135 on test data

## Run it locally
pip install -r requirements.txt
streamlit run app.py

## Files
- explore.ipynb: data exploration and model training
- app.py: Streamlit web app
- model.pkl: trained model
=======
# house-price-prediction
>>>>>>> 7074c762e0a7ece2b14e01bf9a15edb293a84894
