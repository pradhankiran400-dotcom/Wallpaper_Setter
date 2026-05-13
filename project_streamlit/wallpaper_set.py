import streamlit as st
import base64

# 1. Base64 Converter Function
def get_base64(bin_file):
    return base64.b64encode(bin_file).decode()

# 2. Background Setter Function
def set_bg(base64_string):
    bin_str = f"""
    <style>
    .stApp {{
        background-image: linear-gradient(rgba(0,0,0,0.5), rgba(0,0,0,0.5)), 
        url("data:image/png;base64,{base64_string}");
        background-size: cover;
    }}
    </style>
    """
    st.markdown(bin_str, unsafe_allow_html=True)

# UI Part
st.title("📔 Wallpaper Uploader")


uploaded_file = st.file_uploader("Apni wallpaper choose karein", type=["jpg", "png", "jpeg"])

if uploaded_file is not None:
    file_bytes = uploaded_file.read()
    base64_img = get_base64(file_bytes)
    
    # Background set
    set_bg(base64_img)

