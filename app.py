import streamlit as st
import pandas as pd
import plotly.express as px

df = pd.read_csv('data.csv')
st.set_page_config(page_title='Tourism Dashboard', layout='wide')

df['year'] = df['year'].astype(str)

st.title('?? สถิติการท่องเที่ยวไทย')

st.sidebar.header('?? ค้นหาข้อมูล')

regions = st.sidebar.multiselect('เลือกภูมิภาค:', options=df['region'].unique(), default=df['region'].unique())

filtered_df = df[df['region'].isin(regions)]

st.metric('ค่าเฉลี่ยร้อยละการท่องเที่ยว', f'{filtered_df['per_travel'].mean():.2f}%')

st.subheader('?? แนวโน้มรายปี')
fig1 = px.line(filtered_df, x='year', y='per_travel', color='region', markers=True)
st.plotly_chart(fig1, use_container_width=True)

st.subheader('?? เปรียบเทียบร้อยละตามภาค')
fig2 = px.bar(filtered_df, x='region', y='per_travel', color='year', barmode='group')
st.plotly_chart(fig2, use_container_width=True)

st.subheader('?? สัดส่วนภาพรวมปีล่าสุด')
latest_year = df['year'].max()
pie_data = df[df['year'] == latest_year]
fig3 = px.pie(pie_data, values='per_travel', names='region', hole=0.4)
st.plotly_chart(fig3, use_container_width=True)

# Layout adjustment using columns

st.info(f'ข้อมูลอ้างอิงจาก: {df['source'].iloc[0]}')

# Documentation: This app filters tourism data by region and visualizes trends using Plotly.

st.sidebar.caption('จัดทำเพื่อการทดสอบความเข้าใจ Dashboard และ Git')
