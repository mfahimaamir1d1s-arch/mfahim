import os
import streamlit as st
from PIL import Image
import streamlit as st
from os import listdir
from math import ceil
import pandas as pd
#directory = r'images\bike'

st.set_page_config(layout="wide")
st.set_page_config(layout="wide", initial_sidebar_state=97000)
with st.sidebar:
    st.write('## Sidebar')

st.title("Malik Farhan", text_alignment="center")
directory = r'images'
files = listdir(directory)

def initialize():    
    df = pd.DataFrame({'file':files,
                    'incorrect':[False]*len(files),
                    'label':['']*len(files)})
    df.set_index('file', inplace=True)
    return df

if 'df' not in st.session_state:
    df = initialize()
    st.session_state.df = df
else:
    df = st.session_state.df 


controls = st.columns(3)
with controls[0]:
    batch_size = st.select_slider("Batch size:",range(10,110,10))
with controls[1]:
    row_size = st.select_slider("Row size:", range(1,6), value = 5)
num_batches = ceil(len(files)/batch_size)
with controls[2]:
    page = st.selectbox("Page", range(1,num_batches+1))


def update (image, col): 
    df.at[image,col] = st.session_state[f'{col}_{image}']
    if st.session_state[f'incorrect_{image}'] == False:
       st.session_state[f'label_{image}'] = ''
       df.at[image,'label'] = ''

batch = files[(page-1)*batch_size : page*batch_size]

grid = st.columns(row_size)
col = 0
mfa = 0
for image in batch:
    with grid[col]:
        mfa = mfa + 1
        st.image(f'{directory}\{image}', caption=str(page)+str(mfa))
    col = (col + 1) % row_size

