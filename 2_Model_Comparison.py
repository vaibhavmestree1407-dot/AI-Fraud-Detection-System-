import streamlit as st

if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first 🔐")
    st.stop()
import pandas as pd
import plotly.express as px
import joblib

st.title("🤖 Model Comparison")

results = joblib.load("model_results.pkl")

results_df = pd.DataFrame(results)

st.dataframe(results_df)

fig = px.bar(
    results_df,
    x="Model",
    y=["Accuracy", "Precision", "Recall", "F1 Score"],
    barmode="group"
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("### Why Recall is Important?")
st.write("In fraud detection, missing fraud causes financial loss.")