# House Price Prediction

A Machine Learning application that predicts house prices using a Random Forest Regressor.

## Project Overview

This project uses machine learning techniques to estimate house prices based on important property features.

The model was trained using the Ames Housing dataset.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Matplotlib
- Seaborn

## Features

- Data exploration and preprocessing
- Random Forest Regression model
- House price prediction through a web interface
- Interactive user inputs

## Model Performance

- Model: Random Forest Regressor
- Mean Absolute Error (MAE): 19,135

## Project Structure

```text
house-price-prediction/
│
├── app.py
├── explore.ipynb
├── model.pkl
├── requirements.txt
├── README.md
├── .gitignore
└── screenshot.png
```

## Installation

Clone the repository:

```bash
git clone https://github.com/ziisaam/house-price-prediction.git
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

## Screenshot

![House Price Prediction App](screenshot.png)

## Author

GitHub: [ziisaam](https://github.com/ziisaam)