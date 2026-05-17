import streamlit as st
import numpy as np
import pandas as pd

st.set_page_config(layout='wide')

# if 'df' not in st.session_state:
#     st.session_state.df = pd.read_csv('datasets/Online_Retail.csv', encoding='ISO-8859-1')
#     st.session_state.df.drop_duplicates(inplace=True)
#     st.session_state.df['total_price'] = st.session_state.df['Quantity'] * st.session_state.df['UnitPrice']

df = pd.read_excel("datasets\E-commerce dataset\E-commerce dataset.xlsx")
df.drop('Row', axis=1, inplace=True)
df.drop('coloumn', axis=1, inplace=True)

# 	Order ID	  Order Date    	Year	  Month	    Employee	State	City	Quantity	Category	Sub-Category	Sale	Profit	Target	State code
st.header("Retail Stocks Sales")
col1, col2, col3, col4, col5 = st.columns(5, vertical_alignment='center', border=True)
with col1:
    st.metric(label=":blue[Average Price Per Order]", value=str(round(df['Sale'].mean(), 2)) + '$')
with col2:
    st.metric(label=":blue[Total Orders]", value=str(round(df['Order ID'].count(), 2)))
with col3:
    st.metric(label=":blue[Total Sales]", value=str(round(df['Sale'].sum()/1000, 3)).replace('.',',') + '$')
with col4:
    st.metric(label=":blue[Total Saled Products]", value=str(round(df['Quantity'].sum(), 3)))
with col5:
    s = df.groupby('Employee')['Sale'].sum()
    top_employee = s[s==s.max()].index[0]
    st.metric(label=f':blue[Top Employee Sales:] **{top_employee}**', value=s.max())

st.space()

col1, col2, col3 = st.columns([1,2,1], vertical_alignment='center')
with col1:
    st.bar_chart(df.groupby('Year')['Sale'].sum(), x_label='Year', y_label='Total Sales')
with col2:
    st.line_chart(df.groupby('Month')[['Sale','Profit', 'Target']].sum(), x_label='Months', y_label='Total Sales')
with col3:
    st.bar_chart(df.groupby('Category')['Sale'].sum(), x_label='Products Category', y_label='Total Sales')

st.space()

col1, col2 = st.columns(2, vertical_alignment='center', gap='medium')
with col1:
    st.bar_chart(df.groupby('City')['Sale'].sum(), x_label='City', y_label='Total Sales')
with col2:
    st.bar_chart(df.groupby('Sub-Category')['Sale'].sum(), x_label='Sub Category', y_label='Total Sales')


st.divider()

st.dataframe(df)