import streamlit as st
import pandas as pd
from database import get_data

# Set the title of the dashboard
st.title('My Streamlit Dashboard')

# Load data from database
@st.cache_data
def load_data():
    return get_data()

data = load_data()

# Display the data in a table
st.write(data)

# Adding some new features
if st.checkbox('Show Summary'):
    st.write(data.describe())

if st.sidebar.button('Refresh Data'):
    st.experimental_rerun()  
