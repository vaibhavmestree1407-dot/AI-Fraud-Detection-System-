import streamlit as st

# ---------------- LOGIN PROTECTION ----------------
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first 🔐")
    st.stop()

# ---------------- IMPORT LIBRARIES ----------------
import shap
import matplotlib.pyplot as plt
import joblib
import numpy as np
import requests
import plotly.graph_objects as go
import io

from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch

# ---------------- PAGE TITLE ----------------
st.title("💳 Live Fraud Prediction")

# ---------------- LOAD MODEL ----------------
model = joblib.load("model.pkl")

# SHAP Explainer
explainer = shap.Explainer(model)

# ---------------- INPUT ----------------
amount = st.number_input("Transaction Amount", min_value=0.0, value=100.0)

# ---------------- PREDICT BUTTON ----------------
if st.button("Predict"):

    # API CALL
    response = requests.post(
        "http://127.0.0.1:8000/predict",
        json={"amount": amount}
    )

    result = response.json()

    prob = result["fraud_probability"]
    risk = result["risk_level"]

    # Sample data for SHAP
    sample = np.zeros((1, 30))
    sample[0][0] = amount

    # Save to database
    from database import insert_transaction
    insert_transaction(amount, prob, risk)

    # ---------------- FRAUD ANALYSIS ----------------
    st.subheader("Fraud Risk Analysis")

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=prob * 100,
        title={'text': "Fraud Probability (%)"},
        gauge={
            'axis': {'range': [0, 100]},
            'steps': [
                {'range': [0, 30], 'color': "green"},
                {'range': [30, 70], 'color': "yellow"},
                {'range': [70, 100], 'color': "red"}
            ]
        }
    ))

    st.plotly_chart(fig, use_container_width=True)

    # ---------------- RISK LEVEL ----------------
    if prob < 0.3:
        risk = "Low Risk"
        st.success("Low Risk Transaction ✅")
    elif prob < 0.7:
        risk = "Medium Risk"
        st.warning("Medium Risk Transaction ⚠️")
    else:
        risk = "High Risk"
        st.error("High Risk Fraud Transaction 🚨")

    # ---------------- MODEL CONFIDENCE ----------------
    st.write("### Model Confidence Explanation")

    if prob > 0.8:
        st.write("The model is highly confident that this transaction is fraudulent.")
    elif prob > 0.5:
        st.write("The model has moderate confidence.")
    else:
        st.write("The model predicts low fraud probability.")

    # ---------------- PDF REPORT ----------------
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer)
    elements = []
    styles = getSampleStyleSheet()

    elements.append(Paragraph("AI Fraud Detection Report", styles["Title"]))
    elements.append(Spacer(1, 0.5 * inch))

    elements.append(Paragraph(f"Transaction Amount: ${amount}", styles["Normal"]))
    elements.append(Paragraph(f"Fraud Probability: {prob*100:.2f}%", styles["Normal"]))
    elements.append(Paragraph(f"Risk Level: {risk}", styles["Normal"]))

    doc.build(elements)

    st.download_button(
        label="📄 Download Fraud Report (PDF)",
        data=buffer.getvalue(),
        file_name="fraud_report.pdf",
        mime="application/pdf"
    )

    # ---------------- SHAP AI EXPLANATION ----------------
    st.subheader("🔍 AI Model Explanation")

    shap_values = explainer(sample)

    fig, ax = plt.subplots()
    shap.plots.waterfall(shap_values[0], show=False)

    st.pyplot(fig)