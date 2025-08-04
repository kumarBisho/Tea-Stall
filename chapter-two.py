import streamlit as st

st.title("Chai maker")

if st.button("make chai"):
    st.success("your chai is begin brewed!")

add_masala = st.checkbox("add masala")

if add_masala: 
    st.write("You have added masala.")

tea_type = st.radio("select tea base type ",["Milk","Water","Honey"])

st.write(f"Selected tea type is {tea_type}")

flavour=st.selectbox("select flavaur: ",["Adarak","Keshar","Tulshi"])
st.write(f"Selected flavour is {flavour}")

sugar = st.slider("Sugar level: ", 0, 5, 2)
st.write(f"Sugar level is {sugar}")

cups = st.number_input("How many cups: ",min_value=0, max_value=10, step=1)
st.write(f"Number of cups tea is {cups}")

name = st.text_input("Enter your name")
if name:
    st.write(f"Your name is {name}")


dob = st.date_input("Enter your DOB:")

if dob:
    st.write(f"Your dob is {dob}")

currentDate = st.date_input("current date: ",value="today")
diff = currentDate - dob
days = diff.days
age = (int)(days/365)
st.write(f"Your age is {age}")