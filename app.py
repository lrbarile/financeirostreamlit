import streamlit as st
import pandas as pd

# 1. Configuração da página
st.set_page_config(
    page_title="Controle Financeiro Bariles Oficial",
    layout="wide"
)

# 2. Título principal
st.title("Controle de Despesas e Receitas")

# 3. Seções da Aplicação (usaremos abas para organizar)
tab_cadastro, tab_visualizacao = st.tabs(["Transações", "Visualização e Análise"])

with tab_cadastro:
    st.header("Novo Lançamento")

    # Criando o formulário para a entrada de dados
    with st.form("form_transacao", clear_on_submit=True):
        col1, col2, col3 = st.columns(3)

        with col1:
            tipo = st.radio("Tipo:", ["Receita", "Despesa"])
            categoria = st.selectbox("Categoria:", ["Alimentação", "Salário", "Transporte", "Moradia", "Lazer", "Outros"])
        
        with col2:
            valor = st.number_input("Valor (R$):", min_value=0.01, format="%.2f")
            data = st.date_input("Data:")

        with col3:
            descricao = st.text_input("Descrição:")
            st.markdown("---") # Linha divisória para separar
            # Botão de Enviar, deve estar dentro do st.form
            submit_button = st.form_submit_button(label="Registrar Transação")

    # Lógica para salvar os dados
    if submit_button:
        nova_transacao = pd.DataFrame([{
            'Tipo': tipo,
            'Categoria': categoria,
            'Valor': valor,
            'Data': data,
            'Descrição': descricao
        }])
        
        # ⚠️ IMPORTANTE: Em um projeto real, você salvaria isso em um banco de dados
        # Por enquanto, vamos apenas exibir a transação registrada
        st.success("Transação registrada com sucesso!")
        st.dataframe(nova_transacao)

with tab_visualizacao:
    st.header("Dashboard Financeiro")
    # O código do dashboard virá aqui