import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Ethiopia Financial Inclusion Dashboard")

df = pd.read_csv("../data/processed/fi_processed.csv")
forecast = pd.read_csv("../data/processed/forecast.csv")

st.header("Access & Usage Trends")
access = df[df["indicator_code"] == "ACC_OWNERSHIP"]
usage = df[df["indicator_code"] == "USG_DIGITAL_PAYMENT"]

fig = px.line(access, x="observation_date", y="value_numeric", title="Account Ownership")
st.plotly_chart(fig)

fig2 = px.line(usage, x="observation_date", y="value_numeric", title="Digital Payment Usage")
st.plotly_chart(fig2)

st.header("Forecasts (2025–2027)")
fig3 = px.line(forecast, x="year", y="forecast", title="Access Forecast")
st.plotly_chart(fig3)
