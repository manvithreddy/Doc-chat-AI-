import streamlit as st
import requests

API_URL = "http://localhost:8000"

st.title("DocChat AI")

# Document Q&A
doc = st.text_area("Paste Document")
question = st.text_input("Ask Question")

if st.button("Ask"):
    try:
        res = requests.post(
            f"{API_URL}/ask",
            json={"document": doc, "question": question}
        )

        if res.status_code != 200:
            st.error(f"API Error: {res.status_code}")
        else:
            data = res.json()
            st.success(data.get("answer", "No answer"))

    except Exception as e:
        st.error(f"Error: {e}")


# Toxic detection
comment = st.text_input("Enter Comment")

if st.button("Check Toxicity"):
    try:
        res = requests.post(
            f"{API_URL}/predict",
            json={"comment": comment}
        )

        st.write(res.json())

    except Exception as e:
        st.error(f"Error: {e}")