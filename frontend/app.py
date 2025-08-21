import streamlit as st
import requests

st.title("Product Recommendation App")
user_id = st.number_input("Enter user ID", min_value=0, step=1)
if st.button("Get Recommendations"):
    try:
        response = requests.post("http://backend:5000/recommend", json={"user_id": user_id})
        data = response.json()
        st.write("Recommendations:", data.get("recommendations", data.get("error")))
    except Exception as e:
        st.write("Error:", e)
