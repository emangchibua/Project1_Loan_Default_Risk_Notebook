import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="Loan Default Risk")
st.title("Loan Default Risk Prediction")
st.write("This app gives an estimated chance of default. It is for loan officers to review and does not approve or reject a loan.")

data = pd.read_csv("data/CSE bank data project 1 (1).csv")
data["CITY"] = data["CITY"].str.split("[").str[0]
data["STATE"] = data["STATE"].str.split("[").str[0]

model = joblib.load("model/loan_pipeline.joblib")

income = st.number_input("Income", min_value=int(data["Income"].min()), max_value=int(data["Income"].max()), value=5000000, step=10000)
age = st.number_input("Age", min_value=int(data["Age"].min()), max_value=int(data["Age"].max()), value=35)
experience = st.number_input("Experience", min_value=0, max_value=int(data["Experience"].max()), value=5)
married = st.selectbox("Married/Single", sorted(data["Married/Single"].unique()))
house = st.selectbox("House_Ownership", sorted(data["House_Ownership"].unique()))
car = st.selectbox("Car_Ownership", sorted(data["Car_Ownership"].unique()))
profession = st.selectbox("Profession", sorted(data["Profession"].unique()))
city = st.selectbox("CITY", sorted(data["CITY"].unique()))
state = st.selectbox("STATE", sorted(data["STATE"].unique()))
job_years = st.number_input("CURRENT_JOB_YRS", min_value=0, max_value=int(data["CURRENT_JOB_YRS"].max()), value=2)
house_years = st.number_input("CURRENT_HOUSE_YRS", min_value=int(data["CURRENT_HOUSE_YRS"].min()), max_value=int(data["CURRENT_HOUSE_YRS"].max()), value=12)

if st.button("Check risk"):
    row = pd.DataFrame({
        "Income": [income],
        "Age": [age],
        "Experience": [experience],
        "Married/Single": [married],
        "House_Ownership": [house],
        "Car_Ownership": [car],
        "Profession": [profession],
        "CITY": [city],
        "STATE": [state],
        "CURRENT_JOB_YRS": [job_years],
        "CURRENT_HOUSE_YRS": [house_years]
    })
    row["income_per_experience"] = row["Income"] / (row["Experience"] + 1)
    row["started_working_age"] = row["Age"] - row["Experience"]
    try:
        probability = model.predict_proba(row)[0][1]
        st.write("Chance of default:", round(probability, 3))
        if probability >= 0.5:
            st.error("High risk - send for review")
        else:
            st.success("Low risk")
    except Exception as e:
        st.error("Something went wrong: " + str(e))
