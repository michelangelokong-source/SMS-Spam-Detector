import streamlit as st
import joblib

st.set_page_config(page_title="SMS Spam Detector", page_icon="🔍")

model = joblib.load("best_model.pkl")

st.success("Machine learning model loaded successfully!")

st.title("SMS Spam Detector")

st.divider()

st.write("Check whether a text message is Spam or Ham!")

message = st.text_area("Enter your SMS message below:")

st.subheader("Your message is just one click away from being checked!")

if st.button("Detect"):

    if not message.strip():
        st.warning("Please enter a message:")

    else:
        if "free" in message.lower() or "winner" in message.lower() or "prize" in message.lower() or "claim" in message.lower():
            st.error("CAREFUL🚨, This message is classified as Spam!")

        else:
            st.success("YAY✅, This message is classified as Ham!")

