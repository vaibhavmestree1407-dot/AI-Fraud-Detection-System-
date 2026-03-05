import streamlit as st

if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first 🔐")
    st.stop()

st.title("🤖 AI Fraud Assistant")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

user_input = st.chat_input("Ask about fraud detection...")

if user_input:

    st.session_state.messages.append({"role": "user", "content": user_input})

    if "recall" in user_input.lower():
        response = "Recall measures how many fraud cases were correctly detected."
    elif "precision" in user_input.lower():
        response = "Precision measures how many predicted frauds were actually fraud."
    elif "model" in user_input.lower():
        response = "This system uses Logistic Regression and Random Forest models."
    elif "risk" in user_input.lower():
        response = "Risk is calculated using model probability output."
    else:
        response = "This AI system detects fraudulent transactions using machine learning."

    st.session_state.messages.append({"role": "assistant", "content": response})

    with st.chat_message("assistant"):
        st.write(response)