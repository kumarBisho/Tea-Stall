import streamlit as st
import pandas as pd

st.title("Chai Sales Dashboard!")

file = st.file_uploader("Upload your csv file ", type=['csv'])

if file:
    df = pd.read_csv(file)
    st.subheader("Data Preview")
    st.dataframe(df)

if file:
    st.subheader("Summary Stats")
    # st.write(df.describe)
    st.write(df.describe())

if file:
    st.subheader("Filter Data")
    cities = df['City'].unique()
    selected_city = st.selectbox("select your city ", cities)
    df=df[df['City']==selected_city]
    st.dataframe(df)