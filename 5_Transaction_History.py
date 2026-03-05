import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px

st.title("📊 Fraud Transaction History")

# Connect to database
conn = sqlite3.connect("fraud.db")

# Load data
df = pd.read_sql_query("SELECT * FROM transactions", conn)

# If no data
if df.empty:
    st.warning("No transaction history found.")
else:

    st.subheader("📋 Transaction Table")
    st.dataframe(df, use_container_width=True)

    # Fraud vs Normal count
    st.subheader("📈 Fraud Distribution")

    fraud_counts = df["risk"].value_counts()

    fig = px.pie(
        values=fraud_counts.values,
        names=fraud_counts.index,
        title="Fraud vs Normal Transactions"
    )

    st.plotly_chart(fig, use_container_width=True)

    # Transaction amounts chart
    st.subheader("💰 Transaction Amount Analysis")

    fig2 = px.histogram(df, x="amount", nbins=30)

    st.plotly_chart(fig2, use_container_width=True)

    # Download CSV
    st.subheader("⬇ Download Transaction Data")

    csv = df.to_csv(index=False)

    st.download_button(
        label="Download CSV",
        data=csv,
        file_name="transaction_history.csv",
        mime="text/csv"
    )