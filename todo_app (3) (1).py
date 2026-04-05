import streamlit as st
import google.generativeai as genai

genai.configure(api_key= "AIzaSyCB1qaKt4aGkVcSeaNqgaKeLhjv_U_T84A" )
models= genai.list_models()

model= genai.GenerativeModel("gemini-2.5-flash")
st.title("Simple To-Do List")

st.subheader("Experimenting with this Chatbot")

st.write("Hello, how may i help you?")


task = st.text_input("Entre the task")


