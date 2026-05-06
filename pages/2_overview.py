import streamlit as st
import pandas as pd
import plotly.express as px

df = pd.read_csv("loan_data.csv")
df['issue_date'] = pd.to_datetime(df['issue_date'])

st.title("📈 Overview")

# Sidebar Filters
st.sidebar.header("Filters")
state = st.sidebar.multiselect("State", df['state'].unique(), default=df['state'].unique())

df = df[df['state'].isin(state)]

# Row 1
col1, col2 = st.columns(2)

# Donut Chart
fig1 = px.pie(df, names='loan_status', hole=0.5, title="Loan Status")
col1.plotly_chart(fig1, use_container_width=True)

# Monthly Trend
monthly = df.groupby(df['issue_date'].dt.to_period("M")).size().reset_index(name='count')
monthly['issue_date'] = monthly['issue_date'].astype(str)

fig2 = px.line(monthly, x='issue_date', y='count', markers=True, title="Monthly Trend")
col2.plotly_chart(fig2, use_container_width=True)

# Row 2
col3, col4 = st.columns(2)

fig3 = px.bar(df, x='state', title="Loans by State")
col3.plotly_chart(fig3, use_container_width=True)

fig4 = px.bar(df, x='purpose', title="Loan Purpose")
col4.plotly_chart(fig4, use_container_width=True)