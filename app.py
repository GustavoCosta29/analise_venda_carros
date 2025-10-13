import pandas as pd
import streamlit as st
import plotly.express as px

car_data = pd.read_csv('vehicles_us.csv')

st.header('Análise de Dados de Anúncios de Carros nos EUA')

hist_button = st.button('Exibir Histograma de Quilometragem')

if hist_button:
    fig = px.histogram(car_data, x="odometer", title='Histograma de Quilometragem')
    st.plotly_chart(fig, use_container_width=True)
    st.write("Histograma para o conjunto de dados de anúncios de vendas de carros")

scatter_button = st.button('Exibir Gráfico de Dispersão de Quilometragem vs Preço')

if scatter_button:
    fig = px.scatter(car_data, x="odometer", y="price", title='Quilometragem vs Preço')
    st.plotly_chart(fig, use_container_width=True)
    st.write("Gráfico de dispersão para o conjunto de dados de anúncios de vendas de carros")