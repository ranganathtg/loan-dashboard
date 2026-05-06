import streamlit as st
import pandas as pd

df = pd.read_csv("loan_data.csv")

st.title("📋 Loan Details")

search = st.text_input("Search by Purpose")

if search:
    df = df[df['purpose'].str.contains(search, case=False)]

st.dataframe(df, use_container_width=True)