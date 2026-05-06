import streamlit as st
import pandas as pd

df = pd.read_csv("loan_data.csv")

st.title("📊 Summary Dashboard")

# KPIs
total_apps = len(df)
funded = df['loan_amount'].sum()
received = df['received_amount'].sum()
avg_int = df['interest_rate'].mean()
avg_dti = df['dti'].mean()

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Total Applications", total_apps)
col2.metric("Funded Amount", f"${funded:,.0f}")
col3.metric("Received Amount", f"${received:,.0f}")
col4.metric("Avg Interest", f"{avg_int:.2f}%")
col5.metric("Avg DTI", f"{avg_dti:.2f}")

st.divider()

# Good vs Bad Loans
good = df[df['loan_status'] == "Fully Paid"].shape[0]
bad = df[df['loan_status'] == "Charged Off"].shape[0]

st.subheader("Loan Quality")

col1, col2 = st.columns(2)
col1.metric("Good Loans", good)
col2.metric("Bad Loans", bad)