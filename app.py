import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as px
import datetime

st.set_page_config(page_title="My App", page_icon="🚀", layout="wide")

st.title("🌟 Streamlit Demo App")

st.header("Introduction")

st.subheader("This is a smaller heading")

st.text("This is plain text.")

st.caption("Created by Mary Preethi")

st.markdown("[Link](https://streamlit.io/)")

st.write("You can display almost anything here!")

df = pd.DataFrame({"A":[1,2,3],"B":[4,5,6]})
st.dataframe(df)

st.table(df)

st.json({"name": "Yaso", "age": 25})

st.metric(label="Accuracy", value="95%", delta="+2%")

col1,col2,col3 = st.columns([1,2,1])
with col1:
    st.image(r"E:\AI CLASS\vs code\images\cartoon.jpg", caption="Random Image", use_container_width=True)

st.image(r"E:\AI CLASS\vs code\images\green.jpg", caption="Random Image", use_container_width=True)

#st.audio("sample.mp3")

st.video(r"E:\AI CLASS\vs code\video\mov_bbb.mp4")

if st.button("Click Me!"):
    st.write("Button clicked!")

if st.checkbox("Show Data"):
    st.write(df)

option = st.radio("Select a color:", ["Red", "Green", "Blue"])
st.write("You chose:", option)

fruit = st.selectbox("Pick a fruit", ["Apple", "Banana", "Cherry"])
st.write("You selected:", fruit)

choices = st.multiselect("Select options", ["A", "B", "C"])
st.write("Your choices:", choices)

age = st.slider("Select your age", 1, 100, 25)
st.write("Your age is:", age)

name = st.text_input("Enter your name")
st.write("Hello", name)

num = st.number_input("Enter a number", 0, 100)
st.write("You entered:", num)

text = st.text_area("Write something...")
st.write("The passage is about",text)

date = st.date_input("Pick a date", datetime.date.today())
st.write("You selected:", date)

time = st.time_input("Pick a time")
st.write("Time:", time)

file = st.file_uploader("Upload a CSV", type="csv")
if file:
    df = pd.read_csv(file)
    st.write(df.head())

color = st.color_picker("Pick a color", "#00f900")
st.write("Selected color:", color)

# numpy

st.line_chart(np.random.randn(20,2))

st.bar_chart(np.random.randn(20,2))

st.area_chart(np.random.randn(10,2))
# numpy

st.line_chart(np.random.randn(20,2))

st.bar_chart(np.random.randn(20,2))

st.area_chart(np.random.randn(10,2))

# matplotlib

fig, ax = plt.subplots()
ax.plot([1,2,3,4], [10,20,25,30])
st.pyplot(fig)

df = px.data.iris()
fig = px.scatter(df, x="sepal_width", y="sepal_length", color="species")
st.plotly_chart(fig)

st.sidebar.title("Menu")
page = st.sidebar.radio("Go to:", ["Home", "About"])

col1, col2 = st.columns(2)
col1.write("Left column")
col2.write("Right column")

tab1, tab2 = st.tabs(["Tab 1", "Tab 2"])
with tab1:
    st.write("This is tab 1")
with tab2:
    st.write("This is tab 2")

with st.expander("Click to expand"):
    st.write("Hidden content")

with st.container():
    st.header("LOGIN")
    st.write("This is login window")
    st.button("Click me")

st.success("Operation successful!")

st.error("Something went wrong.")

st.warning("Check your inputs.")

st.info("This is just information.")

import time

bar = st.progress(0)
for i in range(100):
    time.sleep(0.01)
    bar.progress(i+1)

with st.spinner("Loading..."):
    time.sleep(2)
st.success("Done!")