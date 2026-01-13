import streamlit as st

st.title("Some basic commands like slider button etc")

age= st.slider("Enter your age", 0,100,25)

city=st.selectbox("Choose your city ",["Pune","Delhi","Haryana","Mumbai"])

if st.button("Show Details"):
    st.write("Age",age)
    st.write("City",city)