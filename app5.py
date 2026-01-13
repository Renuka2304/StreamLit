import streamlit as st

import google.generativeai as genai

st.title("Welcome to my streamlit App")

user_input = st.text_input("Ask me anything")

genai.configure(api_key="AIzaSyDg8EDn4DafwiCFs6hjaab7QTWJqwwUgLg")

model = genai.GenerativeModel("models/gemini-2.5-flash")

if user_input:
    response = model.generate_content(user_input)
    st.write("response:- ",response.text)