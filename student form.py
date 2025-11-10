import streamlit as st

st.set_page_config(page_title="Student Page", page_icon="🎓", layout="wide")

st.title("🎓 Student Registration Page")

st.write("Fill out this simple student registration form below 👇")

# 🧾 Simple formstreamlit run "student form.py"
name = st.text_input("👤 Full Name")
age = st.number_input("🎂 Age", min_value=10, max_value=100)
course = st.selectbox("📘 Course", ["Python", "Data Science", "Web Development", "AI"])
email = st.text_input("📧 Email")
photo = st.file_uploader("📸 Upload Your Photo", type=["jpg", "png"])

# 🟢 Submit button
st.button("Submit")

st.success("✅ Your form is ready to submit!")
