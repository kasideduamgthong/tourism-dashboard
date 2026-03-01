import streamlit as st
import pandas as pd
import plotly.express as px

df = pd.read_csv('data.csv')
st.set_page_config(page_title='Tourism Dashboard', layout='wide')
