import streamlit as st 
import pickle

model = pickle.load(open("target.pkl", "rb"))
le = pickle.load(open("label_encoder.pkl", "rb"))


# for title/heading
st.title("Disease Prediction app")

# dropdown for target

target = st.selectbox("Select target", le.classes_)

#  user inputs

Disease = st.number_input("Enter mileage (in miles)", min_value=0)


# venv -> helps to hold dependencies and environment