import streamlit as st
import pandas as pd
import plotly.express as px

# -------------------------------
# Configuração da página
# -------------------------------
st.set_page_config(
    page_title="Dashboard de Saídas",
    layout="wide"
)

# -------------------------------
# URLs das saídas
# -------------------------------
urls = {
    "Saída 01": "https://docs.google.com/spreadsheets/d/e/2PACX-1vTRuYovKK1C-FEzJDE5CzN5cubXHqZuXzGzvD69XQa7Lj15PKZfmmzyRC8zpyjhq7hst0yEYHJdWYYM/pub?gid=1008601803&single=true&output=csv",
    "Saída 02": "https://docs.google.com/spreadsheets/d/e/2PACX-1vTRuYovKK1C-FEzJDE5CzN5cubXHqZuXzGzvD69XQa7Lj15PKZfmmzyRC8zpyjhq7hst0yEYHJdWYYM/pub?gid=2064448046&single=true&output=csv",
    "Saída 03": "https://docs.google.com/spreadsheets/d/e/2PACX-1vTRuYovKK1C-FEzJDE5CzN5cubXHqZuXzGzvD69XQa7Lj15PKZfmmzyRC8zpyjhq7hst0yEYHJdWYYM/pub?gid=1760261047&single=true&output=csv",
    "Saída 04": "https://docs.google.com/spreadsheets/d/e/2PACX-1vTRuYovKK1C-FEzJDE5CzN5cubXHqZuXzGzvD69XQa7Lj15PKZfmmzyRC8zpyjhq7hst0yEYHJdWYYM/pub?gid=1456659526&single=true&output=csv",
    "Saída 05": "https://docs.google.com/spreadsheets/d/e/2PACX-1vTRuYovKK1C-FEzJDE5CzN5cubXHqZuXzGzvD69XQa7Lj15PKZfmmzyRC8zpyjhq7hst0yEYHJdWYYM/pub?gid=1456659526&single=true&output=csv"
}

# -------------------------------
# Seleção de saída
# -------------------------------
saida_selecionada = st.sidebar.selectbox("Escolha a Saída", list(urls.keys()))

# -------------------------------
# Função para carregar planilha
# -------------------------------
@st.cache_data
def carregar_planilha(url):
    df = pd.read_csv(url)
    df['Ordem'] = range(1, len(df) + 1)  # Para simular evolução
    return df

df_saida = carregar_planilha(urls[saida_selecionada])

# -------------------------------
# Calcular percentual de melhoria por missão
# -------------------------------
# Supondo que cada "ID Teste" seja uma missão distinta
melhoria_percentual = (
    df_saida.groupby('ID Teste')['Pontuação']
    .agg(['first', 'last'])
    .reset_index()
)
melhoria_percentual['Melhoria (%)'] = (
    (melhoria_percentual['last'] - melhoria_percentual['first']) / melhoria_percentual['first']
) * 100

# -------------------------------
# Mostrar tabela
# -------------------------------
st.header(f"{saida_selecionada} - Percentual de Melhoria por Missão")
st.dataframe(melhoria_percentual[['ID Teste', 'first', 'last', 'Melhoria (%)']])

# -------------------------------
# Mostrar gráfico de barras
# -------------------------------
st.header(f"{saida_selecionada} - Gráfico de Percentual de Melhoria")
fig = px.bar(
    melhoria_percentual,
    x='ID Teste',
    y='Melhoria (%)',
    text='Melhoria (%)',
    title=f"Percentual de Melhoria nas Missões - {saida_selecionada}",
    color='Melhoria (%)',
    color_continuous_scale='Viridis'
)
fig.update_layout(
    xaxis_title="Missão",
    yaxis_title="Melhoria (%)",
    template="plotly_white"
)
st.plotly_chart(fig, use_container_width=True)

