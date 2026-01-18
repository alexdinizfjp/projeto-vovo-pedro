import streamlit as st
from streamlit_gsheets import GSheetsConnection
import pandas as pd
from datetime import datetime

# Configuração da Página
st.set_page_config(page_title="Gestão Pomada Vovô Pedro", page_icon="🌿")

# Título e Estética
st.title("🌿 Gestão Fraterna - Pomada Vovô Pedro")
st.markdown("---")

# Conexão com o Google Sheets
# O Streamlit usará as 'Secrets' para autenticar
url = "https://docs.google.com/spreadsheets/d/1B7N1-i4Y7QZCDymCs8xE7Lc3WrR-63V6OzevAEpyu5I/edit?usp=sharing"
conn = st.connection("gsheets", type=GSheetsConnection)

# Menu Lateral
st.sidebar.image("https://cdn-icons-png.flaticon.com/512/2913/2913520.png", width=100)
menu = ["Início", "Cadastrar Assistido", "Controle de Estoque", "Relatórios"]
escolha = st.sidebar.selectbox("Navegação", menu)

if escolha == "Início":
    st.subheader("Bem-vindo ao Trabalho de Auxílio")
    st.write("Este sistema foi criado para organizar a distribuição gratuita de pomadas, garantindo que o auxílio chegue a quem precisa.")
    st.info("💡 'O trabalho é o nosso melhor mestre.' - André Luiz")
    
    # Mostrar um resumo rápido
    st.metric(label="Status do Sistema", value="Online", delta="Pronto para uso")

elif escolha == "Cadastrar Assistido":
    st.subheader("Novo Cadastro de Assistido")
    with st.form(key="form_cliente"):
        nome = st.text_input("Nome do Irmão(ã) Assistido")
        contato = st.text_input("Telefone ou Endereço")
        obs = st.text_area("Observações (Ex: Quantidade de frascos, motivo)")
        botao = st.form_submit_button("Salvar no Sistema")
        
        if botao:
            if nome:
                # Cria uma linha nova com os dados
                novo_dado = pd.DataFrame([{
                    "Centro": nome, 
                    "Contato": contato, 
                    "Data_Cadastro": datetime.now().strftime("%d/%m/%Y"), 
                    "Observacoes": obs
                }])
                
                # Lê os dados atuais da aba 'Centros'
                dados_atuais = conn.read(spreadsheet=url, worksheet="Centros")
                # Junta o novo dado aos antigos
                dados_atualizados = pd.concat([dados_atuais, novo_dado], ignore_index=True)
                # Salva de volta na planilha
                conn.update(spreadsheet=url, worksheet="Centros", data=dados_atualizados)
                
                st.success(f"O cadastro de {nome} foi realizado com amor e salvo com sucesso!")
            else:
                st.error("Por favor, preencha pelo menos o nome.")

elif escolha == "Controle de Estoque":
    st.subheader("Movimentação de Pomadas")
    tipo = st.selectbox("Tipo de Movimentação", ["Entrada (Produção)", "Saída (Doação)"])
    qtd = st.number_input("Quantidade de Frascos", min_value=1, step=1)
    
    if st.button("Registrar Movimentação"):
        # Aqui você pode adicionar a lógica similar à de cima para a aba 'Estoque'
        st.warning("Registro de movimentação processado (Integração com aba Estoque pendente).")

elif escolha == "Relatórios":
    st.subheader("Lista de Assistidos e Centros")
    # Lê os dados da aba 'Centros' da sua planilha
    try:
        df = conn.read(spreadsheet=url, worksheet="Centros")
        st.dataframe(df, use_container_width=True)
    except Exception as e:
        st.error("Ainda não existem dados cadastrados ou a aba 'Centros' não foi encontrada.")
