import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Bank Loan Dashboard",
    page_icon="🏦",
    layout="wide"
)

# ---------------- LOAD DATA ----------------
df = pd.read_csv("loan_data.csv")
df['issue_date'] = pd.to_datetime(df['issue_date'])

# ---------------- SIDEBAR ----------------
st.sidebar.image(
    "https://cdn-icons-png.flaticon.com/512/3135/3135715.png",
    width=100
)

st.sidebar.title("📊 Filters")

state = st.sidebar.multiselect(
    "Select State",
    df['state'].unique(),
    default=df['state'].unique()
)

grade = st.sidebar.multiselect(
    "Select Grade",
    df['grade'].unique(),
    default=df['grade'].unique()
)

term = st.sidebar.multiselect(
    "Loan Term",
    df['term'].unique(),
    default=df['term'].unique()
)

filtered_df = df[
    (df['state'].isin(state)) &
    (df['grade'].isin(grade)) &
    (df['term'].isin(term))
]

# ---------------- TITLE ----------------
st.markdown(
    """
    <h1 style='text-align: center; color: #1f77b4;'>
    🏦 BANK LOAN ANALYSIS DASHBOARD
    </h1>
    """,
    unsafe_allow_html=True
)

st.markdown("---")

# ---------------- KPI SECTION ----------------
total_apps = len(filtered_df)
total_funded = filtered_df['loan_amount'].sum()
total_received = filtered_df['received_amount'].sum()
avg_int = filtered_df['interest_rate'].mean()
avg_dti = filtered_df['dti'].mean()

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("📌 Total Applications", f"{total_apps}")
col2.metric("💰 Funded Amount", f"${total_funded:,.0f}")
col3.metric("💵 Received Amount", f"${total_received:,.0f}")
col4.metric("📈 Avg Interest", f"{avg_int:.2f}%")
col5.metric("📊 Avg DTI", f"{avg_dti:.2f}")

st.markdown("---")

# ---------------- CHART ROW 1 ----------------
col1, col2 = st.columns(2)

# Donut Chart
loan_status = filtered_df['loan_status'].value_counts().reset_index()
loan_status.columns = ['loan_status', 'count']

fig1 = px.pie(
    loan_status,
    names='loan_status',
    values='count',
    hole=0.5,
    title="Loan Status Distribution"
)

col1.plotly_chart(fig1, use_container_width=True)

# Monthly Trend
monthly = filtered_df.groupby(
    filtered_df['issue_date'].dt.to_period("M")
).size().reset_index(name='count')

monthly['issue_date'] = monthly['issue_date'].astype(str)

fig2 = px.line(
    monthly,
    x='issue_date',
    y='count',
    markers=True,
    title="Monthly Loan Applications"
)

col2.plotly_chart(fig2, use_container_width=True)

# ---------------- CHART ROW 2 ----------------
col3, col4 = st.columns(2)

# State Analysis
state_chart = filtered_df.groupby('state')['loan_amount'].sum().reset_index()

fig3 = px.bar(
    state_chart,
    x='state',
    y='loan_amount',
    title="Funded Amount by State",
    text_auto=True
)

col3.plotly_chart(fig3, use_container_width=True)

# Purpose Analysis
purpose_chart = filtered_df.groupby('purpose')['loan_amount'].sum().reset_index()

fig4 = px.bar(
    purpose_chart,
    x='purpose',
    y='loan_amount',
    title="Loan Purpose Analysis",
    text_auto=True
)

col4.plotly_chart(fig4, use_container_width=True)

# ---------------- CHART ROW 3 ----------------
col5, col6 = st.columns(2)

# Home Ownership
fig5 = px.histogram(
    filtered_df,
    x='home_ownership',
    title="Home Ownership Analysis"
)

col5.plotly_chart(fig5, use_container_width=True)

# Employment Length
fig6 = px.histogram(
    filtered_df,
    x='emp_length',
    title="Employment Length Distribution"
)

col6.plotly_chart(fig6, use_container_width=True)

# ---------------- DETAILS TABLE ----------------
st.markdown("---")

st.subheader("📋 Loan Details Table")

search = st.text_input("🔍 Search Purpose")

if search:
    filtered_df = filtered_df[
        filtered_df['purpose'].str.contains(search, case=False)
    ]

st.dataframe(filtered_df, use_container_width=True)

# ---------------- FOOTER ----------------
st.markdown("---")

st.markdown(
    """
    <center>
    Developed using Streamlit • Plotly • Python
    </center>
    """,
    unsafe_allow_html=True
)