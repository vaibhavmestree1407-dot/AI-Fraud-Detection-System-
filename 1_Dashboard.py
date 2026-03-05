import streamlit as st

if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first 🔐")
    st.stop()
import pandas as pd
import plotly.express as px

st.title("📊 Fraud Analytics Dashboard")

@st.cache_data
def load_data():
    return pd.read_csv("creditcard.csv")

df = load_data()

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.metric("Total Transactions", len(df))
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.metric("Fraud Cases", df["Class"].sum())
    st.markdown('</div>', unsafe_allow_html=True)

with col3:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    fraud_rate = (df["Class"].sum()/len(df))*100
    st.metric("Fraud Rate (%)", f"{fraud_rate:.2f}%")
    st.markdown('</div>', unsafe_allow_html=True)

st.divider()

fig = px.pie(df, names="Class", hole=0.4)
st.plotly_chart(fig, use_container_width=True)

fig2 = px.histogram(df, x="Amount", color="Class", nbins=50)
st.plotly_chart(fig2, use_container_width=True)

st.divider()
st.subheader("🔎 High Value Fraud Transactions")

high_value_fraud = df[(df["Class"] == 1) & (df["Amount"] > 1000)]

st.write("Fraud transactions above $1000:")
st.dataframe(high_value_fraud.head(10))