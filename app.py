import streamlit as st
import joblib

model=joblib.load("model.pkl")

st.title("House Price Predictor🏠")
st.write("Estimate a house price in Ames,lowa(USA)based on key features.")

quality=st.slider("Overall auality(1-10)",1,10,5)
area=st.number_input("Living area(aq ft)",300,6000,1500)
garage=st.slider("Garage capacity(number of cars)",0,4,1)
year=st.number_input("Year built",1870,2010,1990)
basement=st.number_input("Basement area (sq ft)",0,6000,800)

if st.button("Predict"):
    price=model.predict([[quality,area,garage,year,basement]])[0]
    st.success(f"Estimated price:${price:,.0f}") 

