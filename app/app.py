import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px

# configurações básicas da página
st.set_page_config(
    page_title="Dashboard Escolar",
    layout="wide"
)

st.title("📊 Dashboard de Análise de Desempenho Escolar")


# leitura e tratamento do arquivo

@st.cache_data
def carregar_dados():
    df = pd.read_csv("FinalStudentsPerformance.csv", sep=";")
    
    # padroniza os nomes das colunas
    df.columns = (
        df.columns
        .str.replace(r"[\s\t\n]+", " ", regex=True)
        .str.strip()
        .str.lower()
    )
    return df

df = carregar_dados()


# métricas iniciais
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total de Alunos", df.shape[0])
col2.metric("Média Math", round(df["math score"].mean(), 2))
col3.metric("Média Reading", round(df["reading score"].mean(), 2))
col4.metric("Média Writing", round(df["writing score"].mean(), 2))

st.divider()


# comparação por categorias
st.header("📌 Comparações por Categorias")
st.subheader("Notas por Gênero")

cols = st.columns(3)

for i, materia in enumerate(["math score", "reading score", "writing score"]):
    fig, ax = plt.subplots(figsize=(4, 3))
    
    sns.barplot(
        data=df,
        x="gender",
        y=materia,
        palette="Set2",
        ci=None,
        ax=ax
    )
    
    ax.set_xlabel("Gênero")
    ax.set_ylabel(f"Média {materia.replace(' score', '').title()}")
    
    cols[i].pyplot(fig)
    plt.close(fig)

st.divider()


# curso preparatório e tipo de almoço
st.subheader("Curso Preparatório e Tipo de Almoço")
col_prep, col_lunch = st.columns(2)

# curso preparatório
prep = df.groupby("test preparation course")[
    ["math score", "reading score", "writing score"]
].mean().reset_index()

prep_melt = prep.melt(
    id_vars="test preparation course",
    var_name="Disciplina",
    value_name="Média"
)

fig, ax = plt.subplots(figsize=(4, 3))
sns.barplot(
    data=prep_melt,
    x="test preparation course",
    y="Média",
    hue="Disciplina",
    palette="Set2",
    ax=ax
)

ax.set_xlabel("Curso Preparatório")
ax.set_ylabel("Média")
ax.legend(title="")

col_prep.pyplot(fig)
plt.close(fig)

# tipo de almoço
lunch = df.groupby("lunch")[
    ["math score", "reading score", "writing score"]
].mean().reset_index()

lunch_melt = lunch.melt(
    id_vars="lunch",
    var_name="Disciplina",
    value_name="Média"
)

fig, ax = plt.subplots(figsize=(4, 3))
sns.barplot(
    data=lunch_melt,
    x="lunch",
    y="Média",
    hue="Disciplina",
    palette="Set3",
    ax=ax
)

ax.set_xlabel("Tipo de Almoço")
ax.set_ylabel("Média")
ax.legend(title="")

col_lunch.pyplot(fig)
plt.close(fig)

st.divider()


# grupo étnico e escolaridade dos pais
st.subheader("Grupo Étnico e Nível Educacional dos Pais")
col_race, col_parent = st.columns(2)

# grupo étnico
race = df.groupby("race/ethnicity")[
    ["math score", "reading score", "writing score"]
].mean().reset_index()

race_melt = race.melt(
    id_vars="race/ethnicity",
    var_name="Disciplina",
    value_name="Média"
)

fig, ax = plt.subplots(figsize=(4, 3))
sns.barplot(
    data=race_melt,
    x="race/ethnicity",
    y="Média",
    hue="Disciplina",
    palette="Set1",
    ax=ax
)

ax.set_xlabel("Grupo Étnico")
ax.set_ylabel("Média")
ax.legend(title="")

col_race.pyplot(fig)
plt.close(fig)

# escolaridade dos pais
parent = df.groupby("parental level of education")[
    ["math score", "reading score", "writing score"]
].mean().reset_index()

parent_melt = parent.melt(
    id_vars="parental level of education",
    var_name="Disciplina",
    value_name="Média"
)

fig, ax = plt.subplots(figsize=(4, 3))
sns.barplot(
    data=parent_melt,
    x="parental level of education",
    y="Média",
    hue="Disciplina",
    palette="Set1",
    ax=ax
)

plt.xticks(rotation=45)
ax.set_xlabel("Nível Educacional dos Pais")
ax.set_ylabel("Média")
ax.legend(title="")

col_parent.pyplot(fig)
plt.close(fig)

st.divider()


# distribuição das notas
st.header("📌 Distribuição Geral das Notas")

cols_hist = st.columns(3)

for i, materia in enumerate(["math score", "reading score", "writing score"]):
    fig = px.histogram(
        df,
        x=materia,
        nbins=20,
        marginal="box",
        title=f"Distribuição — {materia.replace(' score', '').title()}"
    )
    
    cols_hist[i].plotly_chart(fig, use_container_width=True)
