import streamlit as st
import time

# Page config
st.set_page_config(
    page_title="My First Streamlit App",
    page_icon="🚀",
    layout="centered"
)

# Title & description
st.title("🚀 Simple Streamlit UI Demo")
st.write("This is a basic Streamlit app with inputs, buttons and live output.")

# Sidebar
st.sidebar.header("Settings")
theme = st.sidebar.selectbox("Choose theme", ["Light", "Dark", "System"])
show_time = st.sidebar.checkbox("Show current time")

# Main content
name = st.text_input("Enter your name")
age = st.number_input("Enter your age", min_value=1, max_value=120, step=1)

col1, col2 = st.columns(2)

with col1:
    submit = st.button("Submit")

with col2:
    clear = st.button("Clear")

if submit:
    st.success(f"Hello {name}! You are {age} years old.")

if clear:
    st.experimental_rerun()

# Slider
level = st.slider("Select your skill level", 0, 100, 50)
st.progress(level)

# Checkbox section
if show_time:
    st.info(f"Current time: {time.strftime('%H:%M:%S')}")

# File upload
uploaded_file = st.file_uploader("Upload a file")

if uploaded_file:
    st.write("File name:", uploaded_file.name)
    st.write("File size:", uploaded_file.size, "bytes")

# Footer
st.markdown("---")
st.caption("Built with Streamlit ❤️")
