import streamlit as st
import pandas as pd
import plotly.express as px
import seaborn as sns

st.title("Diamond Prediction")

df = pd.read_csv('diamonds.csv')

sidebar=st.sidebar
sidebar.title("Filters")

cut_options = list(df.cut.unique())
cut_options.append('All')

selected_cut = sidebar.selectbox("Select Diamond Cut", cut_options)

if selected_cut == 'All':
    filtered_data = df
else:
    filtered_data = df[df['cut'] == selected_cut]

color_options = list(df.color.unique())
color_options.append('All')

selected_color = sidebar.selectbox("Select color of the diamond", color_options)

if selected_color == 'All':
    filtered_data = df
else:
    filtered_data = df[df['color'] == selected_color]

clarity_options = list(df.clarity.unique())
clarity_options.append('All')

selected_clarity = sidebar.selectbox("Select Diamond Clarity", clarity_options)

if selected_clarity == 'All':
    filtered_data = df
else:
    filtered_data = df[df['clarity'] == selected_clarity]

# if box == "cut":
#     filtered_data = df
# else:
#     filtered_data=df[df['price'] == box]

# if box == "color":
#     filtered_data = df
# else:
#     filtered_data=df[df['price'] == box]

# if box == "clarity":
#     filtered_data = df
# else:
#     filtered_data=df[df['price'] == box]

class_data = filtered_data.groupby('cut').count()['price']
plot2 = px.bar(class_data,color=class_data.index,title="Diamond Cut Graph")
st.plotly_chart(plot2)

class_data1 = filtered_data.groupby('color').count()['price']
plot3 = px.bar(class_data1,color=class_data1.index,title="Diamond Color graph")
st.plotly_chart(plot3)

class_data2 = filtered_data.groupby('clarity').count()['price']
plot4 = px.bar(class_data2,color=class_data2.index,title="Diamond clarity graph")
st.plotly_chart(plot4)

plot5 = px.scatter_3d(filtered_data, x='x',y='y',z='z',
           color = 'color',title='Diamond Prediction')
st.plotly_chart(plot5)

plot6 = px.scatter(filtered_data, x='x',y='y',
           color = 'color',title='Diamond Prediction')
st.plotly_chart(plot6)

histogram = df.groupby("depth")["carat"].count().reset_index()
plot7 = px.histogram(histogram, x="depth", y="carat")
st.plotly_chart(plot7)

histogram = df.groupby("table")["price"].count().reset_index()
plot8 = px.histogram(histogram, x="table", y="price")
st.plotly_chart(plot8)
#make histogram of carat depth table price
#make scattered 3d graph of x,y,z
#make scattered 2d graph of x,y,z