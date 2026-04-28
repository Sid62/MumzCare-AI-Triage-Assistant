import streamlit as st
import requests

st.title("Mumz AI Customer Support Triage")

message = st.text_area("Enter customer message")

if st.button("Analyze"):

    response = requests.post(
        "http://127.0.0.1:8000/triage",
        json={"message": message}
    )

    if response.status_code == 200:
        data = response.json()

        st.write("Intent:", data["intent"])
        st.write("Urgency:", data["urgency"])
        st.write("Sentiment:", data["sentiment"])
        st.write("Action:", data["suggested_action"])
        st.write("Escalate:", data["escalate"])
        st.write("Confidence:", data["confidence"])
        st.write("Reply:", data["suggested_reply"])