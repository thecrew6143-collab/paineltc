import streamlit as st
import pandas as pd
import plotly.express as px

# -------------------------------
# Configuração da página
# -------------------------------
st.set_page_config(
    page_title="Dashboard de Missões",
    layout="wide"
)

# -------------------------------
# URLs das 14 missões
# -------------------------------
urls = {
    "Missão 01": "https://docs.google.com/spreadsheets/d/e/2PACX-1vTRuYovKK1C-FEzJDE5CzN5cubXHqZuXzGzvD69XQa7Lj15PKZfmmzyRC8zpyjhq7hst0yEYHJdWYYM/pub?gid=1328389352&single=true&output=csv",
    "Missão 02": "https://docs.google.com/spreadsheets/d/e/2PACX-1vTRuYovKK1C-FEzJDE5CzN5cubXHqZuXzGzvD69XQa7Lj15PKZfmmzyRC8zpyjhq7hst0yEYHJdWYYM/pub?gid=2081596503&single=true&output=csv",
    "Missão 03": "https://docs.google.com/spreadsheets/d/e/2PACX-1vTRuYovKK1C-FEzJDE5CzN5cubXHqZuXzGzvD69XQa7Lj15PKZfmmzyRC8zpyjhq7hst0yEYHJdWYYM/pub?gid=1851247677&single=true&output=csv",
    "Missão 04": "https://docs.google.com/spreadsheets/d/e/2PACX-1vTRuYovKK1C-FEzJDE5CzN5cubXHqZuXzGzvD69XQa7Lj15PKZfmmzyRC8zpyjhq7hst0yEYHJdWYYM/pub?gid=1520590222&single=true&output=csv",
    "Missão 05": "https://docs.google.com/spreadsheets/d/e/2PACX-1vTRuYovKK1C-FEzJDE5CzN5cubXHqZuXzGzvD69XQa7Lj15PKZfmmzyRC8zpyjhq7hst0yEYHJdWYYM/pub?gid=1999701476&single=true&output=csv",
    "Missão 06": "https://docs.google.com/spreadsheets/d/e/2PACX-1vTRuYovKK1C-FEzJDE5CzN5cubXHqZuXzGzvD69XQa7Lj15PKZfmmzyRC8zpyjhq7hst0yEYHJdWYYM/pub?gid=1653076161&single=true&output=csv",
    "Missão 07": "https://docs.google.com/spreadsheets/d/e/2PACX-1vTRuYovKK1C-FEzJDE5CzN5cubXHqZuXzGzvD69XQa7Lj15PKZfmmzyRC8zpyjhq7hst0yEYHJdWYYM/pub?gid=1775788177&single=true&output=csv",
    "Missão 08": "https://docs.google.com/spreadsheets/d/e/2PACX-1vTRuYovKK1C-FEzJDE5CzN5cubXHqZuXzGzvD69XQa7Lj15PKZfmmzyRC8zpyjhq7hst0yEYHJdWYYM/pub?gid=1775788177&single=true&output=csv",
    "Missão 09": "https://docs.google.com/spreadsheets/d/e/2PACX-1vTRuYovKK1C-FEzJDE5CzN5cubXHqZuXzGzvD69XQa7Lj15PKZfmmzyRC8zpyjhq7hst0yEYHJdWYYM/pub?gid=667614461&single=true&output=csv",
    "Missão 10": "https://docs.google.com/spreadsheets/d/e/2PACX-1vTRuYovKK1C-FEzJDE5CzN5cubXHqZuXzGzvD69XQa7Lj15PKZfmmzyRC8zpyjhq7hst0yEYHJdWYYM/pub?gid=218456511&single=true&output=csv",
    "Missão 11": "https://docs.google.com/spreadsheets/d/e/2PACX-1vTRuYovKK1C-FEzJDE5CzN5cubXHqZuXzGzvD69XQa7Lj15PKZfmmzyRC8zpyjhq7hst0yEYHJdWYYM/pub?gid=1002944230&single=true&output=csv",
    "Missão 12": "https://docs.google.com/spreadsheets/d/e/2PACX-1vTRuYovKK1C-FEzJDE5CzN5cubXHqZuXzGzvD69XQa7Lj15PKZfmmzyRC8zpyjhq7hst0yEYHJdWYYM/pub?gid=1887688551&single=true&output=csv",
    "Missão 13": "https://docs.google.com/spreadsheets/d/e/2PACX-1vTRuYovKK1C-FEzJDE5CzN5cubXHqZuXzGzvD69XQa7Lj15PKZfmmzyRC8zpyjhq7hst0yEYHJdWYYM/pub?gid=202334414&single=true&output=csv",
    "Missão 14": "https://docs.google.com/spreadsheets/d/e/2PACX-1vTRuYovKK1C-FEzJDE5CzN5cubXHqZuXzGzvD69XQa7Lj15PKZfmmzyRC8zpyjhq7hst0yEYHJdWYYM/pub?gid=838222531&single=true&output=csv"
}

# -------------------------------
# Seleção de missão na sidebar
# -------------------------------
missao_selecionada = st.sidebar.selectbox("Escolha a Missão", list(urls.keys()))

# -------------------------------
# Função para carregar planilha
# -------------------------------
@st.cache_data
def carregar_planilha(url):
    df = pd.read_csv(url)
    df['Ordem'] = range(1, len(df) + 1)  # Simula evolução temporal
    return df

# -------------------------------
# Carregar dados da missão selecionada
# -------------------------------
df = carregar_planilha(urls[missao_selecionada])

# -------------------------------
# Mostrar tabela
# -------------------------------
st.header(f"{missao_selecionada} - Tabela de Dados")
st.dataframe(df)

# -------------------------------
# Mostrar gráfico da evolução de pontuação
# -------------------------------
st.header(f"{missao_selecionada} - Evolução da Pontuação")
fig = px.line(
    df,
    x='Ordem',
    y='Pontuação',
    markers=True,
    title=f"Evolução da Pontuação - {missao_selecionada}"
)
fig.update_layout(
    xaxis_title="Ordem dos Testes",
    yaxis_title="Pontuação",
    template="plotly_white"
)
st.plotly_chart(fig, use_container_width=True)
