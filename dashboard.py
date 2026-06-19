import streamlit as st
import pandas as pd
from Student_analytics import load_data, calculate_performance

st.title(" TEYZIX CORE - Student Dashboard")

df = load_data()

if df.empty:
    st.warning("No data available")
    st.stop()

# Apply performance
df[['Total','Average','Percentage','Grade']] = df.apply(
    lambda row: pd.Series(calculate_performance(row)), axis=1
)

st.subheader("Student Data")
st.dataframe(df)

st.subheader(" Top Performers")
st.dataframe(df.sort_values(by="Average", ascending=False).head(3))

st.subheader("Weak Students")
st.dataframe(df[df["Average"] < 60])

st.subheader(" Class Wise Performance")
st.dataframe(df.groupby("Class")["Average"].mean())