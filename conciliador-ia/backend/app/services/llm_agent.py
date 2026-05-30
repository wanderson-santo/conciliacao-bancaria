import re
import pandas as pd
import google.generativeai as genai

# ==========================================
# HIGIENIZAÇÃO DE DADOS (Tarefa 7.2)
# ==========================================
def higienizar_texto(texto: str) -> str:
    """Procura por padrões de CPF e CNPJ e mascara os dados sensíveis."""
    if not isinstance(texto, str):
        return texto
    
    # Mascara CPF (ex: 123.456.789-00 ou 12345678900)
    texto = re.sub(r'\b\d{3}\.?\d{3}\.?\d{3}-?\d{2}\b', '[CPF REMOVIDO]', texto)
    
    # Mascara CNPJ (ex: 12.345.678/0001-90)
    texto = re.sub(r'\b\d{2}\.?\d{3}\.?\d{3}/?\d{4}-?\d{2}\b', '[CNPJ REMOVIDO]', texto)
    
    return texto

def higienizar_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """Aplica a máscara em todo o DataFrame para proteger os dados antes de enviar à IA."""
    df_limpo = df.copy()
    
    # Se existir uma coluna chamada "Histórico" ou "Descricao", limpamos ela
    colunas_texto = [col for col in df_limpo.columns if col.lower() in ["histórico", "historico", "descrição", "descricao", "memo"]]
    
    for col in colunas_texto:
        df_limpo[col] = df_limpo[col].apply(higienizar_texto)
        
    return df_limpo

# ==========================================
# GERAÇÃO DO RELATÓRIO (Tarefa 7.3)
# ==========================================
def gerar_relatorio_ia(df_extrato_pendente: pd.DataFrame, df_razao_pendente: pd.DataFrame, api_key: str) -> str:
    """
    Monta o prompt, insere os dados anonimizados e consulta o LLM.
    """
    if df_extrato_pendente.empty and df_razao_pendente.empty:
        return "Parabéns! Nenhuma pendência encontrada. Conciliação 100%."

    # Configura a chave fornecida pelo usuário
    genai.configure(api_key=api_key)
    
    # Higieniza os dados
    extrato_seguro = higienizar_dataframe(df_extrato_pendente)
    razao_seguro = higienizar_dataframe(df_razao_pendente)

    # Convertendo os DataFrames para texto (limitando a 30 linhas para não estourar o limite de tokens)
    extrato_str = extrato_seguro.head(30).to_string(index=False)
    razao_str = razao_seguro.head(30).to_string(index=False)

    # O Engenheiro de Prompt entra em ação:
    prompt = f"""
    Você é um Analista Financeiro Sênior especialista em conciliação bancária complexa.
    Abaixo estão as tabelas de registros que o sistema automatizado NÃO conseguiu conciliar.
    
    EXTRATO BANCÁRIO (Pendências):
    {extrato_str}
    
    RAZÃO CONTÁBIL (Pendências):
    {razao_str}
    
    Sua tarefa:
    1. Analise cuidadosamente os valores, datas e descrições.
    2. Encontre padrões que expliquem o motivo da não conciliação (ex: um depósito engloba várias notas fiscais, ou houve desconto de tarifa do cartão).
    3. Escreva um relatório estruturado em formato Markdown apontando suas sugestões de cruzamento para que o operador humano avalie.
    4. Seja direto, profissional e NÃO invente dados. Se não houver relação óbvia, diga que não há relação.
    """

    try:
        # Usamos o modelo flash por ser extremamente rápido e barato/gratuito
        model = genai.GenerativeModel('gemini-flash-latest')
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Erro ao gerar relatório com IA: {str(e)}"