import streamlit as st

# Configuração da página
st.set_page_config(page_title="Painel de Testes The Crew", layout="wide")

# ====== CSS GLOBAL ======
st.markdown(
    """
    <style>
    body {
        background-color: #f4f6f9;
        font-family: "Segoe UI", sans-serif;
    }
    /* Cabeçalho */
    .header {
        background: linear-gradient(90deg, #2563eb, #1e3a8a);
        padding: 20px 40px;
        border-radius: 12px;
        color: white;
        display: flex;
        align-items: center;
        justify-content: space-between;
    }
    .header h1 {
        margin: 0;
        font-size: 28px;
    }
    .header p {
        margin: 0;
        font-size: 14px;
        opacity: 0.9;
    }
    /* Cards */
    .card {
        background-color: white;
        padding: 20px;
        border-radius: 12px;
        text-align: center;
        box-shadow: 0 2px 6px rgba(0,0,0,0.1);
        transition: transform 0.2s, box-shadow 0.2s;
    }
    .card:hover {
        transform: translateY(-3px);
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }
    .card-title {
        font-size: 18px;
        font-weight: bold;
        margin-top: 10px;
    }
    .card-desc {
        font-size: 13px;
        color: #6b7280;
        margin-bottom: 10px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ====== CABEÇALHO ======
st.markdown(
    """
    <div class="header">
        <div>
            <h1>Painel de Testes The Crew</h1>
            <p>Sistema de análise e acompanhamento de testes – Temporada Unearthed</p>
        </div>
        <div>
            <a href='#'>
                <button style="
                    background-color:white;
                    color:#2563eb;
                    padding:8px 16px;
                    border:none;
                    border-radius:8px;
                    font-weight:bold;
                    cursor:pointer;
                ">📊 Relatório Geral</button>
            </a>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

# ====== KPIs ======
st.write(" ")
kpi1, kpi2, kpi3 = st.columns(3)
kpi1.metric("📊 Tipos de Teste", 6)
kpi2.metric("✅ Testes Concluídos", 268)
kpi3.metric("⚙️ Melhorias Aplicadas", 34)

st.write("---")

# ====== GRID DE TESTES ======
st.subheader("Testes Disponíveis")

def criar_card(imagem, titulo, descricao, link):
    st.markdown(
        f"""
        <a href="{link}" style="text-decoration:none; color:inherit;">
        <div class="card">
            <img src="{imagem}" width="200">
            <div class="card-title">{titulo}</div>
            <div class="card-desc">{descricao}</div>
        </div></a>
        """,
        unsafe_allow_html=True
    )



testes = [
    {
        "imagem": "https://i.pinimg.com/236x/78/a6/da/78a6da54b6e410b2e1843d63bb84ac63.jpg",
        "titulo": "Testes de Giro",
        "descricao": "Análise de precisão e controle de rotação do robô",
        "link": "teste_giro",
    },
    {
        "imagem": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRhk8jgSlRRhIFtU0tA038n3pv3zgyUe_hwxA&s",
        "titulo": "Testes de Reta",
        "descricao": "Avaliação de movimentação linear e estabilidade",
        "link": "teste_reta"

    },
    {
        "imagem": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQApWNDk97J5-UENF7t-9akNp0y6tkxs0Nn-A&s",
        "titulo": "Testes de Saídas",
        "descricao": "Avaliação de movimentação linear e estabilidade",
        "link": "teste_saida",
    },
    {
        "imagem": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQApWNDk97J5-UENF7t-9akNp0y6tkxs0Nn-A&s",
        "titulo": "Testes de Missões",
        "descricao": "Avaliação de movimentação linear e estabilidade",
        "link": "teste_missoes",
    },
    {
        "imagem": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcR9eceoUV_GudljZlK4hbyluBiPJSRwYe-arg&s",
        "titulo": "Testes de Rodas",
        "descricao": "Avaliação de movimentação linear e estabilidade",
        "link": "teste_rodas",
    },
    {
        "imagem": "data:image/jpeg;base64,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",
        "titulo": "Testes de Rounds",
        "descricao": "Avaliação de movimentação linear e estabilidade",
        "link": "teste_rounds",
    }
]

cols = st.columns(5)
for i, teste in enumerate(testes):
    with cols[i % 5]:
        criar_card(
            teste["imagem"],
            teste["titulo"],
            teste["descricao"],
            teste["link"],
        )



