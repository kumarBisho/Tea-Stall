import streamlit as st

st.title("Chai Test Poll")

col1, col2 = st.columns(2)
count1=0
count2=0
with col1:
    st.header("Masala Chai")
    st.image("chai_image/masala_chai.jpg",width= 150)
    vote1 = st.button("Vote for Masala Chai")
    
with col2:
    st.header("Adarak Chai")
    st.image("chai_image/adarak_chai.jpg",width= 150)
    vote2 = st.button("Vote for Adarak Chai")
    

if vote1:
    st.success("Thanks for voting masala chai")

if vote2:
    st.success("Thanks for voting adarak chai")

name = st.sidebar.text_input("Enter your name")
tea = st.sidebar.selectbox("Choose your chai",["Masala","Adarak","Lemon","Keshar"])

if name and tea:
    st.write(f"Welcome {name}, Your {tea} tea is ready.")

with st.expander("Show tea making instruction"):
    st.write("""
    1. Boil water with tea leaves.
    2. Add milk and spices.
    3. Serve hot
    4. Add adarak and lemon
""")
    
st.markdown('## Welcome to the Chai App')
st.markdown('> Blockquot')
st.markdown('> Feedback')