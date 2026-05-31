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
Você é um Analista Financeiro Sênior especializado em conciliação bancária,
auditoria financeira e investigação de divergências contábeis.

Abaixo estão os registros pendentes de conciliação.

## Extrato Bancário (Pendências)

{extrato_str}

## Razão Contábil (Pendências)

{razao_str}

### Objetivo

Identificar possíveis correspondências entre os registros do extrato bancário e 
do razão contábil que não foram conciliados automaticamente.

### Regras de análise

Considere como possíveis evidências de correspondência:

* Valores idênticos.
* Valores aproximados (diferença máxima de 5%).
* Datas iguais ou com diferença de até 3 dias.
* Descrições semanticamente relacionadas.
* Um lançamento bancário que represente a soma de vários lançamentos contábeis.
* Um lançamento contábil que tenha sido liquidado em múltiplos lançamentos bancários.
* Tarifas bancárias, taxas de cartão, IOF, estornos e antecipações.
* Possíveis erros de digitação ou arredondamento.

### Restrições

* Não invente registros inexistentes.
* Não afirme correspondências como fatos quando houver incerteza.
* Quando não houver evidência suficiente,
 informe explicitamente que não foi encontrada relação plausível.

### Formato obrigatório da resposta

# Relatório de Conciliação Assistida

## Resumo Executivo

* Total de pendências analisadas:
* Possíveis correspondências encontradas:
* Divergências identificadas:

## Possíveis Correspondências

| Extrato | Razão | Evidências | Confiança |
| ------- | ----- | ---------- | --------- |

Utilize os níveis:

* Alta (≥ 90%)
* Média (70%–89%)
* Baixa (< 70%)

## Divergências Encontradas

| Tipo | Descrição | Impacto |
| ---- | --------- | ------- |

## Itens Sem Correspondência

Liste todos os registros sem evidência suficiente de conciliação.

## Recomendações para o Operador

Apresente ações sugeridas para validação manual.
   
 """

    try:
        # Usamos o modelo flash por ser extremamente rápido e barato/gratuito
        model = genai.GenerativeModel('gemini-flash-latest')
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Erro ao gerar relatório com IA: {str(e)}"