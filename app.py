import streamlit as st
import joblib

# Load saved model and vectorizer
vectorizer = joblib.load("vectorizer.jb")
model = joblib.load("lr_model.jb")

# App title and description
st.title("📰 Fake News Detector")
st.write("Enter a news article below to check whether it is **Fake** or **Real**.")

# User input
news_input = st.text_area("📝 News Article:", "")

# Prediction button
if st.button("Check News"):
    if news_input.strip():
        try:
            # Transform input using the fitted vectorizer
            transform_input = vectorizer.transform([news_input])
            prediction = model.predict(transform_input)

            # Show result
            if prediction[0] == 1:
                st.success("✅ The News is Real!")
            else:
                st.error("❌ The News is Fake!")
        except Exception as e:
            st.error(f"⚠️ An error occurred: {e}")
    else:
        st.warning("⚠️ Please enter some text to check.")
