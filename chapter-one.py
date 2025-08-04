import streamlit as st

st.title("Hello streamlit app")
st.subheader("Brewed with streamlit")
st.text("welcome to my first streamlit app")
st.write("write your favoriate variety of content")

fruits = st.selectbox("seclect your option: ",["Apple","Banana","Orange","Grapes","Lemon","Papaya"])

st.write(f"You choose {fruits} as a favoriate fruits!")

st.success(f"your {fruits} has brewed.")

language = st.selectbox("Choose your programming language: ",["C","C++","Python","Java","JavaScript","CSharp","Angular"])
st.success(f"You have choosen {language} as a programming language to write code.")