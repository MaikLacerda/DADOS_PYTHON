import streamlit as st
import pandas as pd
import plotly.express as px

# --- configurando criação da Página --- 
# Define o titulo da página, o icone e o layout para ocupar a largura inteira.

st.set_page_config(
    page_title="Dashboard de Salários na Área de Dados",
    page_icon="📊",
    layout="wide"
)

# --- Carregamento dos dados ---
df = pd.read_csv("https://raw.githubusercontent.com/vqrca/dashboard_salarios_dados/refs/heads/main/dados-imersao-final.csv")

