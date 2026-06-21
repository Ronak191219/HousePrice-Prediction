import streamlit as st
import pandas as pd
import joblib

# Load Model
model = joblib.load("model.pkl")

st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠",
    layout="centered"
)

st.title("🏠 House Price Prediction")

st.write("Fill the details below to predict the estimated house price.")

with st.form("prediction_form"):

    area = st.number_input(
        "Area (sq ft)",
        min_value=500,
        value=5000,
        step=100
    )

    bedrooms = st.number_input(
        "Bedrooms",
        min_value=1,
        value=3
    )

    bathrooms = st.number_input(
        "Bathrooms",
        min_value=1,
        value=2
    )

    stories = st.number_input(
        "Stories",
        min_value=1,
        value=2
    )

    parking = st.number_input(
        "Parking",
        min_value=0,
        value=1
    )

    mainroad = st.selectbox(
        "Main Road",
        ["Yes","No"]
    )

    guestroom = st.selectbox(
        "Guest Room",
        ["Yes","No"]
    )

    basement = st.selectbox(
        "Basement",
        ["Yes","No"]
    )

    hotwater = st.selectbox(
        "Hot Water Heating",
        ["Yes","No"]
    )

    airconditioning = st.selectbox(
        "Air Conditioning",
        ["Yes","No"]
    )

    prefarea = st.selectbox(
        "Preferred Area",
        ["Yes","No"]
    )

    furnishing = st.selectbox(
        "Furnishing Status",
        [
            "Furnished",
            "Semi-Furnished",
            "Unfurnished"
        ]
    )

    predict = st.form_submit_button("Predict Price")

if predict:

    new_house = pd.DataFrame({

        "area":[area],
        "bedrooms":[bedrooms],
        "bathrooms":[bathrooms],
        "stories":[stories],
        "parking":[parking],

        "mainroad_yes":[mainroad=="Yes"],
        "guestroom_yes":[guestroom=="Yes"],
        "basement_yes":[basement=="Yes"],
        "hotwaterheating_yes":[hotwater=="Yes"],
        "airconditioning_yes":[airconditioning=="Yes"],
        "prefarea_yes":[prefarea=="Yes"],

        "furnishingstatus_semi-furnished":[
            furnishing=="Semi-Furnished"
        ],

        "furnishingstatus_unfurnished":[
            furnishing=="Unfurnished"
        ]

    })

    prediction = model.predict(new_house)

    st.success(
        f"🏡 Estimated House Price : ₹ {prediction[0]:,.2f}"
    )