import streamlit as st
import pandas as pd

st.title("🍞 Consulta de Preços - Casa do Panificador")

try:
	df = pd.read_excel("tabela.xlsx")
	busca = st.text_input("Digite o modelo ou descrição do produto (ex: Gelopar):")

	if busca:
		resultado = df[
			df['DESCRIÇÃO'].str.contains(busca, case=False, na=False) |
			df['MODELO'].str.contains(busca, case=False, na=False)
		]

		if not resultado.empty:
			st.success(f"Encontramos {len(resultado)} item(ns):")
			tabela_tela = resultado[['MODELO', 'DESCRIÇÃO', 'CUSTO', 'VISTA', 'CARTAO']].copy()
			tabela_tela['CUSTO'] = tabela_tela['CUSTO'].apply(lambda x: "R$ " + f"{float(x):,.2f}".replace(",", "X").replace(".", ",").replace("X", ".") if pd.notnull(x) else "")
			tabela_tela['VISTA'] = tabela_tela['VISTA'].apply(lambda x: "R$ " + f"{float(x):,.2f}".replace(",", "X").replace(".", ",").replace("X", ".") if pd.notnull(x) else "")
			tabela_tela['CARTAO'] = tabela_tela['CARTAO'].apply(lambda x: "R$ " + f"{float(x):,.2f}".replace(",", "X").replace(".", ",").replace("X", ".") if pd.notnull(x) else "")
			st.dataframe(tabela_tela)
		else:
			st.warning("Nenhum produto encontrado com esse nome.")
	else:
		st.info("Aguardando busca... Digite algo para começar.")

except Exception as e:
	st.error("Erro na leitura da tabela.")
	st.write(f"Detalhe técnico: {e}")