import pandas as pd
import plotly.express as px
import streamlit as st


st.set_page_config(
    page_title='Desafio 2 - Reprodução Humana Assistida',
    layout='wide')


dataframe = pd.read_csv(
    'DADOS_ABERTOS_PROCEDIMENTO_CELULA_EMBRIAO (1).csv',
    sep=';',
    encoding='latin-1' #arquivo usa ; e acentuação, então deve ser carregado assim
)




st.title(
    'DASHBOARD - Reprodução Humana Assistida (ANVISA)'
)


consulta_sp_2021 = dataframe.query(
    "NU_ANO_REFERENCIA == 2021 and CO_UF == 'SP'"
).loc[
    :,
    [
        'QT_EMBRIOES_CONGELADOS_FIV_35_MAIS',
        'QT_GESTACOES_MAIORES_35',
        'QT_CICLOS_REALIZADOS_FIV_35_MAIS'
    ]
]

st.subheader('Dados de São Paulo - 2021')

st.dataframe(consulta_sp_2021)

media_regiao = (
    dataframe.groupby('DS_REGIAO')
    ['QT_PRCDMNT_SEMEN_DOADOR']
    .mean()
)



fig1 = px.bar(
    x=media_regiao.index,
    y=media_regiao.values,
    color=media_regiao.index,
    color_discrete_sequence=px.colors.qualitative.Set3,
    title='Média de Procedimentos com Sêmen de Doador por Região'
)

st.plotly_chart(fig1, width='stretch')

media_uf = (
    dataframe.groupby('CO_UF')
    ['QT_EMBRIOES_CONGELADOS_FIV_35_MAIS']
    .mean()
)


fig2 = px.histogram(
    x=media_uf.index,
    y=media_uf.values,
    labels={
        'x': 'UF',
        'y': 'Média de Embriões Congelados'
    },
    title='Embriões Congelados Produzidos com Oócitos de Pacientes Maiores de 35 Anos'
)

st.plotly_chart(fig2, width='stretch')


gestacoes_ano = (
    dataframe.groupby('NU_ANO_REFERENCIA')
    ['QT_GESTACOES_CLINICAS_OBTIDAS']
    .sum()
    .reset_index()
)


fig3 = px.pie(
    gestacoes_ano,
    values='QT_GESTACOES_CLINICAS_OBTIDAS',
    names='NU_ANO_REFERENCIA',
    title='Gestações Clínicas Obtidas por Ano'
)

fig3.update_traces(
    textinfo='label+percent+value'
)

st.plotly_chart(fig3, width='stretch')


fig4 = px.histogram(
    dataframe,
    x='CO_UF',
    y='QT_GESTACOES_MAIORES_35',
    title='Gestações Clínicas em Pacientes Maiores de 35 Anos por UF',
    labels={
        'CO_UF': 'UF',
        'QT_GESTACOES_MAIORES_35': 'Quantidade de Gestações'
    }
)

st.plotly_chart(fig4, width='stretch')
