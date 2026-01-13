import streamlit as st

st.title("Make a simple calculator app")

num1=st.number_input("Enter first number")
num2=st.number_input("Enter second number")

operation=st.selectbox("Choose a operation",["addition","subtract","multiplication","division"])

if st.button("calculator"):
    if operation == "addition":
        result = num1 + num2
    elif operation == "subtract":
        result = num1 - num2
    elif operation == "multiplication":
        result = num1 * num2
    elif operation == "division":
        result = num1/num2
        
        