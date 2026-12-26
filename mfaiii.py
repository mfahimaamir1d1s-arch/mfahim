import streamlit as st
import pandas as pd

st.set_page_config(layout="wide")
st.set_page_config(layout="wide", initial_sidebar_state=97000)
with st.sidebar:
    st.write('## Sidebar')

st.title("Malik Farhan", text_alignment="center")
directory = r'images'
images = ["im1.jpg", "im2.jpg","im3.jpg", "im4.jpg","im5.jpg"]
captions = ["First", "Second", "Third","1First", "2Second"]

#st.image(images, caption=captions, width="stretch")



cols_per_row = 3

for start in range(0, len(images), cols_per_row):
    cols = st.columns(cols_per_row)
    for col, img in zip(cols, images[start : start + cols_per_row]):
        col.image(img, caption=img, width="stretch")
