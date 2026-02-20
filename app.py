import streamlit as st
import joblib

# Load your trained model
pipe = joblib.load("sentiment_model.pkl")


st.title("Tweet Sentiment Analysis App")
st.write("Enter a tweet to predict its sentiment:")

# Input from user
user_input = st.text_area("Tweet here")

if st.button("Predict"):
    if user_input.strip() == "":
        st.warning("Please enter some text!")
    else:
        pred = pipe.predict([user_input])[0]
        sentiment = "Positive 😊" if pred == 1 else "Negative 😢"
        st.success(f"Sentiment: {sentiment}")

